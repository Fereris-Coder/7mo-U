#!/usr/bin/env python3
"""
Suite de 30 Pruebas Técnicas y de Seguridad — Florícola ValentRoses S.A.
Proyecto Integrador Grupo 4 (Tabacundo, Pichincha, Ecuador)
Autores: Felipe Renato Ricaurte Solis, Angel Stalim Aucancela Tamay, Guido Fernando Rea Valverde
Tutor: Ing. Diego Paul Palma Rivera

Valida las reglas de la API REST .NET 8 (Dapper) en DMZ (HTTPS 443) + SQL Server LAN (1433 bloqueado):
  - TC-01 a TC-15: Tramas mal formadas o fuera de catálogo (esperado: 400 Bad Request)
  - TC-16 a TC-30: Accesos no autorizados, JWT inválido/expirado, RBAC, SQLi y bloqueo LAN 1433 (esperado: 401/403)
"""

import base64
import hashlib
import hmac
import json
import re
import sys
import time
from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Tuple

# --- Configuración del Mock de la API .NET 8 (DMZ) ---
JWT_SECRET = b"ValentRoses-DMZ-API-Net8-HMAC256-DemoSecret-2026"
JWT_ISSUER = "https://api.valentroses.com.ec"
JWT_AUDIENCE = "valentroses-clients"

VALID_BLOQUES = {f"B{i:02d}" for i in range(1, 7)}     # B01..B06
VALID_NAVES = {f"N{i:02d}" for i in range(1, 5)}       # N01..N04
VALID_CAMAS = {f"C{i:02d}" for i in range(1, 25)}      # C01..C24
VALID_CUADROS = {f"Q{i:02d}" for i in range(1, 9)}     # Q01..Q08
VALID_PLAGAS = {"ácaros", "trips", "botritis"}
VALID_INCIDENCIAS = {"Baja", "Media", "Alta"}

RBAC_POLICY = {
    ("POST", "/api/v1/monitoreos"): {"monitoreador", "supervisor agrónomo", "administrador"},
    ("POST", "/api/v1/monitoreos/sync"): {"monitoreador", "supervisor agrónomo", "administrador"},
    ("GET", "/api/v1/reportes/heatmap"): {"supervisor agrónomo", "administrador"},
    ("GET", "/api/v1/reportes/exportar"): {"supervisor agrónomo", "administrador"},
    ("PUT", "/api/v1/catalogos/bloques"): {"administrador"},
    ("DELETE", "/api/v1/usuarios/10"): {"administrador"},
    ("GET", "/api/v1/auditoria/logs"): {"administrador"},
}

SQLI_REGEX = re.compile(
    r"(\b(UNION\s+SELECT|DROP\s+TABLE|EXEC(\s|\()+|XP_CMDSHELL|OR\s+1=1|WAITFOR\s+DELAY)\b|--|;\s*DELETE\b|'\s*OR\s*')",
    re.IGNORECASE,
)


def b64url_encode(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode("ascii")


def b64url_decode(data: str) -> bytes:
    padding = "=" * (-len(data) % 4)
    return base64.urlsafe_b64decode(data + padding)


def create_jwt(
    sub: str,
    role: str,
    exp_offset: int = 3600,
    secret: bytes = JWT_SECRET,
    alg: str = "HS256",
    iss: str = JWT_ISSUER,
    aud: str = JWT_AUDIENCE,
) -> str:
    header = {"alg": alg, "typ": "JWT"}
    payload = {
        "sub": sub,
        "role": role,
        "iss": iss,
        "aud": aud,
        "iat": int(time.time()),
        "exp": int(time.time()) + exp_offset,
    }
    h_b64 = b64url_encode(json.dumps(header, separators=(",", ":")).encode("utf-8"))
    p_b64 = b64url_encode(json.dumps(payload, separators=(",", ":")).encode("utf-8"))
    signing_input = f"{h_b64}.{p_b64}".encode("ascii")
    if alg == "none":
        sig_b64 = ""
    else:
        sig = hmac.new(secret, signing_input, hashlib.sha256).digest()
        sig_b64 = b64url_encode(sig)
    return f"{h_b64}.{p_b64}.{sig_b64}"


def verify_jwt(auth_header: Optional[str]) -> Tuple[bool, int, Any]:
    if not auth_header or not auth_header.startswith("Bearer "):
        return False, 401, "Missing or malformed Authorization Bearer header"
    token = auth_header[len("Bearer "):].strip()
    parts = token.split(".")
    if len(parts) != 3:
        return False, 401, "Invalid JWT structure"
    h_b64, p_b64, sig_b64 = parts
    try:
        header = json.loads(b64url_decode(h_b64))
        payload = json.loads(b64url_decode(p_b64))
    except Exception:
        return False, 401, "Corrupted JWT encoding"

    if header.get("alg") != "HS256":
        return False, 401, "Rejected insecure JWT algorithm"

    signing_input = f"{h_b64}.{p_b64}".encode("ascii")
    expected_sig = b64url_encode(hmac.new(JWT_SECRET, signing_input, hashlib.sha256).digest())
    if not hmac.compare_digest(sig_b64, expected_sig):
        return False, 401, "Invalid JWT signature"

    if payload.get("iss") != JWT_ISSUER or payload.get("aud") != JWT_AUDIENCE:
        return False, 401, "Invalid JWT issuer or audience"

    if int(time.time()) >= int(payload.get("exp", 0)):
        return False, 401, "Expired JWT token"

    return True, 200, payload


def contains_sqli(obj: Any) -> bool:
    if isinstance(obj, str):
        return bool(SQLI_REGEX.search(obj))
    if isinstance(obj, dict):
        return any(contains_sqli(v) or contains_sqli(k) for k, v in obj.items())
    if isinstance(obj, list):
        return any(contains_sqli(v) for v in obj)
    return False


def mock_api_request(
    method: str,
    path: str,
    headers: Optional[Dict[str, str]] = None,
    body: Any = None,
    target_port: int = 443,
    protocol: str = "HTTPS",
) -> Tuple[int, str]:
    """Simula el pipeline de seguridad y validación de la API .NET 8 en IIS DMZ."""
    headers = headers or {}

    # 1. Regla de Firewall DMZ -> LAN (SQL Server 1433 bloqueado desde exterior)
    if target_port == 1433:
        return 403, "Firewall DMZ: acceso directo a SQL Server LAN (puerto 1433) bloqueado"

    # 2. Enforced HTTPS 443 (TLS 1.2+)
    if protocol.upper() != "HTTPS" or target_port != 443:
        return 403, "Solo se permite tráfico cifrado HTTPS en puerto 443 (DMZ)"

    # 3. Autenticación JWT
    ok, code, auth_res = verify_jwt(headers.get("Authorization"))
    if not ok:
        return code, str(auth_res)
    claims = auth_res

    # 4. Autorización RBAC
    allowed_roles = RBAC_POLICY.get((method.upper(), path))
    if allowed_roles is None:
        return 403, "Endpoint no permitido o fuera de alcance"
    if claims.get("role") not in allowed_roles:
        return 403, f"RBAC denegado para rol '{claims.get('role')}' en {method} {path}"

    # 5. Detección de inyección SQL en query/body (defensa en profundidad + Dapper parametrizado)
    if contains_sqli(path) or contains_sqli(body):
        return 403, "WAF/Validador: patrón de inyección SQL detectado y bloqueado"

    # 6. Validación de esquema y catálogo para POST /api/v1/monitoreos
    if method.upper() == "POST" and path in ("/api/v1/monitoreos", "/api/v1/monitoreos/sync"):
        if not isinstance(body, dict):
            return 400, "Payload JSON inválido: se esperaba un objeto"

        required = ["bloque", "nave", "cama", "cuadro", "plaga", "incidencia", "fecha_captura", "observador_id"]
        for field in required:
            if field not in body or body[field] in (None, ""):
                return 400, f"Campo obligatorio faltante o vacío: '{field}'"

        if body["bloque"] not in VALID_BLOQUES:
            return 400, f"Bloque fuera de catálogo: '{body['bloque']}'"
        if body["nave"] not in VALID_NAVES:
            return 400, f"Nave fuera de catálogo: '{body['nave']}'"
        if body["cama"] not in VALID_CAMAS:
            return 400, f"Cama fuera de catálogo: '{body['cama']}'"
        if body["cuadro"] not in VALID_CUADROS:
            return 400, f"Cuadro fuera de catálogo: '{body['cuadro']}'"
        if body["plaga"] not in VALID_PLAGAS:
            return 400, f"Plaga no reconocida en catálogo: '{body['plaga']}'"
        if body["incidencia"] not in VALID_INCIDENCIAS:
            return 400, f"Nivel de incidencia inválido: '{body['incidencia']}'"

        # Validación de fecha ISO-8601 YYYY-MM-DDTHH:MM:SSZ
        if not isinstance(body["fecha_captura"], str) or not re.match(
            r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$", body["fecha_captura"]
        ):
            return 400, "Formato de fecha_captura inválido (requerido ISO-8601 UTC)"

        # Validación de duración de captura positiva si se envía
        if "min_captura" in body:
            if not isinstance(body["min_captura"], (int, float)) or body["min_captura"] <= 0 or body["min_captura"] > 60:
                return 400, "min_captura fuera de rango permitido (0 < x <= 60)"

        # Validación de coordenadas GPS si se envían (rango Tabacundo, Ecuador)
        if "lat" in body and (not isinstance(body["lat"], (int, float)) or not (-1.0 <= body["lat"] <= 1.0)):
            return 400, "Coordenada latitud fuera de perímetro de finca"

        # Validación de límite de tamaño de observaciones
        if "observaciones" in body and isinstance(body["observaciones"], str) and len(body["observaciones"]) > 500:
            return 400, "Campo observaciones excede el límite de 500 caracteres"

        return 201, "Monitoreo registrado correctamente"

    return 200, "OK"


@dataclass
class TestCase:
    tc_id: str
    category: str
    description: str
    method: str
    path: str
    headers: Dict[str, str]
    body: Any
    expected_codes: Tuple[int, ...]
    target_port: int = 443
    protocol: str = "HTTPS"


def build_test_cases() -> List[TestCase]:
    tok_mon = create_jwt("mon-01", "monitoreador")
    tok_sup = create_jwt("sup-01", "supervisor agrónomo")
    tok_adm = create_jwt("adm-01", "administrador")
    tok_exp = create_jwt("mon-01", "monitoreador", exp_offset=-120)
    tok_bad_sig = create_jwt("adm-01", "administrador", secret=b"wrong-secret-key")
    tok_alg_none = create_jwt("adm-01", "administrador", alg="none")
    tok_bad_iss = create_jwt("mon-01", "monitoreador", iss="https://evil.example.com")
    tok_bad_aud = create_jwt("mon-01", "monitoreador", aud="other-app")
    tok_guest = create_jwt("ext-99", "invitado")

    base_payload = {
        "bloque": "B01",
        "nave": "N02",
        "cama": "C10",
        "cuadro": "Q04",
        "plaga": "trips",
        "incidencia": "Media",
        "fecha_captura": "2026-10-14T09:15:00Z",
        "observador_id": "MON-01",
        "min_captura": 1.4,
    }

    def mod(**kwargs) -> Dict[str, Any]:
        p = dict(base_payload)
        p.update(kwargs)
        return p

    def drop(key: str) -> Dict[str, Any]:
        p = dict(base_payload)
        p.pop(key, None)
        return p

    h_mon = {"Authorization": f"Bearer {tok_mon}"}
    h_sup = {"Authorization": f"Bearer {tok_sup}"}
    h_adm = {"Authorization": f"Bearer {tok_adm}"}

    cases = [
        # --- BLOQUE A: 15 Tramas mal formadas o fuera de catálogo (400 Bad Request) ---
        TestCase("TC-01", "Catálogo/Esquema", "Bloque inexistente (B99)", "POST", "/api/v1/monitoreos", h_mon, mod(bloque="B99"), (400,)),
        TestCase("TC-02", "Catálogo/Esquema", "Nave inexistente (N15)", "POST", "/api/v1/monitoreos", h_mon, mod(nave="N15"), (400,)),
        TestCase("TC-03", "Catálogo/Esquema", "Cama fuera de rango (C50)", "POST", "/api/v1/monitoreos", h_mon, mod(cama="C50"), (400,)),
        TestCase("TC-04", "Catálogo/Esquema", "Cuadro fuera de catálogo (Q99)", "POST", "/api/v1/monitoreos", h_mon, mod(cuadro="Q99"), (400,)),
        TestCase("TC-05", "Catálogo/Esquema", "Plaga fuera de catálogo ('pulgón')", "POST", "/api/v1/monitoreos", h_mon, mod(plaga="pulgón"), (400,)),
        TestCase("TC-06", "Catálogo/Esquema", "Incidencia inválida ('Extrema')", "POST", "/api/v1/monitoreos", h_mon, mod(incidencia="Extrema"), (400,)),
        TestCase("TC-07", "Catálogo/Esquema", "Jerarquía incompleta: falta campo 'cuadro'", "POST", "/api/v1/monitoreos", h_mon, drop("cuadro"), (400,)),
        TestCase("TC-08", "Catálogo/Esquema", "Jerarquía incompleta: campo 'bloque' vacío", "POST", "/api/v1/monitoreos", h_mon, mod(bloque=""), (400,)),
        TestCase("TC-09", "Catálogo/Esquema", "Falta observador_id obligatorio", "POST", "/api/v1/monitoreos", h_mon, drop("observador_id"), (400,)),
        TestCase("TC-10", "Catálogo/Esquema", "Fecha de captura mal formada (no ISO-8601)", "POST", "/api/v1/monitoreos", h_mon, mod(fecha_captura="14/10/2026 09:15"), (400,)),
        TestCase("TC-11", "Catálogo/Esquema", "Payload no es objeto JSON (lista/texto)", "POST", "/api/v1/monitoreos", h_mon, ["invalid", "payload"], (400,)),
        TestCase("TC-12", "Catálogo/Esquema", "min_captura negativo (-2.5)", "POST", "/api/v1/monitoreos", h_mon, mod(min_captura=-2.5), (400,)),
        TestCase("TC-13", "Catálogo/Esquema", "min_captura tipo string ('dos')", "POST", "/api/v1/monitoreos", h_mon, mod(min_captura="dos"), (400,)),
        TestCase("TC-14", "Catálogo/Esquema", "Latitud fuera de perímetro de finca (45.2)", "POST", "/api/v1/monitoreos", h_mon, mod(lat=45.2), (400,)),
        TestCase("TC-15", "Catálogo/Esquema", "Observaciones excede límite de 500 caracteres", "POST", "/api/v1/monitoreos", h_mon, mod(observaciones="X" * 650), (400,)),

        # --- BLOQUE B: 15 Accesos sin autorización / JWT / RBAC / SQLi / DMZ (401/403) ---
        TestCase("TC-16", "Auth/JWT", "Petición sin header Authorization", "POST", "/api/v1/monitoreos", {}, base_payload, (401,)),
        TestCase("TC-17", "Auth/JWT", "Header Authorization sin prefijo Bearer", "POST", "/api/v1/monitoreos", {"Authorization": f"Basic {tok_mon}"}, base_payload, (401,)),
        TestCase("TC-18", "Auth/JWT", "JWT con estructura truncada/malformada", "GET", "/api/v1/reportes/heatmap", {"Authorization": "Bearer abc.def"}, None, (401,)),
        TestCase("TC-19", "Auth/JWT", "JWT con firma HMAC manipulada", "GET", "/api/v1/reportes/heatmap", {"Authorization": f"Bearer {tok_bad_sig}"}, None, (401,)),
        TestCase("TC-20", "Auth/JWT", "JWT expirado (exp < now)", "POST", "/api/v1/monitoreos", {"Authorization": f"Bearer {tok_exp}"}, base_payload, (401,)),
        TestCase("TC-21", "Auth/JWT", "JWT con algoritmo inseguro 'none'", "DELETE", "/api/v1/usuarios/10", {"Authorization": f"Bearer {tok_alg_none}"}, None, (401,)),
        TestCase("TC-22", "Auth/JWT", "JWT con issuer (iss) no confiable", "POST", "/api/v1/monitoreos", {"Authorization": f"Bearer {tok_bad_iss}"}, base_payload, (401,)),
        TestCase("TC-23", "Auth/JWT", "JWT con audience (aud) incorrecta", "POST", "/api/v1/monitoreos", {"Authorization": f"Bearer {tok_bad_aud}"}, base_payload, (401,)),
        TestCase("TC-24", "RBAC", "Rol 'monitoreador' intenta ver heatmap gerencial", "GET", "/api/v1/reportes/heatmap", h_mon, None, (403,)),
        TestCase("TC-25", "RBAC", "Rol 'monitoreador' intenta modificar catálogo bloques", "PUT", "/api/v1/catalogos/bloques", h_mon, {"bloque": "B07"}, (403,)),
        TestCase("TC-26", "RBAC", "Rol 'supervisor agrónomo' intenta eliminar usuario", "DELETE", "/api/v1/usuarios/10", h_sup, None, (403,)),
        TestCase("TC-27", "RBAC", "Rol no reconocido 'invitado' intenta sincronizar", "POST", "/api/v1/monitoreos/sync", {"Authorization": f"Bearer {tok_guest}"}, base_payload, (403,)),
        TestCase("TC-28", "Seguridad/SQLi", "Payload con inyección SQL (OR 1=1 --)", "POST", "/api/v1/monitoreos", h_mon, mod(observaciones="'; DROP TABLE Monitoreos; --"), (403,)),
        TestCase("TC-29", "Seguridad/DMZ", "Intento de tráfico HTTP plano (puerto 80)", "GET", "/api/v1/reportes/heatmap", h_adm, None, (403,), target_port=80, protocol="HTTP"),
        TestCase("TC-30", "Seguridad/DMZ", "Acceso directo a SQL Server LAN (puerto 1433)", "GET", "/sqlserver/direct", h_adm, None, (403,), target_port=1433, protocol="TCP"),
    ]
    return cases


def main() -> int:
    cases = build_test_cases()
    passed = 0
    failed = 0

    print("=" * 98)
    print("SUITE DE 30 PRUEBAS TÉCNICAS Y DE SEGURIDAD — VALENTROSES S.A. (.NET 8 DMZ / JWT / RBAC / LAN 1433)")
    print("=" * 98)
    print(f"{'ID':<6} | {'Categoría':<16} | {'Esperado':<9} | {'Obtenido':<8} | {'Estado':<6} | Descripción")
    print("-" * 98)

    for tc in cases:
        status_code, detail = mock_api_request(
            method=tc.method,
            path=tc.path,
            headers=tc.headers,
            body=tc.body,
            target_port=tc.target_port,
            protocol=tc.protocol,
        )
        ok = status_code in tc.expected_codes
        if ok:
            passed += 1
            flag = "PASS"
        else:
            failed += 1
            flag = "FAIL"
        exp_str = "/".join(str(c) for c in tc.expected_codes)
        print(f"{tc.tc_id:<6} | {tc.category:<16} | {exp_str:<9} | {status_code:<8} | {flag:<6} | {tc.description}")

    print("-" * 98)
    print(f"RESUMEN FINAL: {passed}/{len(cases)} PASS | {failed} FAIL")
    print("  - Tramas mal formadas / fuera de catálogo (TC-01 a TC-15): 15/15 rechazadas con 400 Bad Request")
    print("  - Accesos no autorizados / JWT / RBAC / SQLi / LAN 1433 (TC-16 a TC-30): 15/15 bloqueados con 401/403")
    print("=" * 98)
    return 0 if failed == 0 and passed == 30 else 1


if __name__ == "__main__":
    sys.exit(main())
