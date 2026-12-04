<?php
header('Content-Type: application/json; charset=utf-8');
header('Access-Control-Allow-Origin: *');
require_once 'Modelo/cls_persona.php';

$post = json_decode(file_get_contents('php://input'), true);

if (isset($post['accion'])) {

    // ACCIÓN 1: LOGIN
    if ($post['accion'] == 'loggin') {
        $persona = new cls_persona();
        $rs = $persona->loggin($post['usuario'], $post['clave']);
        if (mysqli_num_rows($rs) > 0) {
            $row = mysqli_fetch_assoc($rs);
            $respuesta = json_encode(array(
                "estado" => true,
                "codigo" => $row['cod_persona'],
                "nombre" => $row['nom_persona'] . " " . $row['ape_persona']
            ));
        } else {
            $respuesta = json_encode(array("estado" => false, "mensaje" => "Usuario o clave incorrecto"));
        }
        echo $respuesta;
    }

    // ACCIÓN 2: CREAR CUENTA (también acepta 'cuenta')
    if ($post['accion'] == 'crear' || $post['accion'] == 'cuenta') {
        $persona = new cls_persona();
        $ver = $persona->vcedula($post['cedula']);
        if (mysqli_num_rows($ver) > 0) {
            echo json_encode(array("estado" => false, "mensaje" => "La cédula ya está registrada en el sistema"));
        } else {
            $rs = $persona->insert($post['cedula'], $post['nombre'], $post['apellido'], $post['clave'], $post['correo']);
            if ($rs) {
                echo json_encode(array("estado" => true, "mensaje" => "Cuenta creada satisfactoriamente"));
            } else {
                echo json_encode(array("estado" => false, "mensaje" => "Error al crear la cuenta"));
            }
        }
    }

    // ACCIÓN 3: VERIFICAR CÉDULA
    if ($post['accion'] == 'vcedula') {
        $persona = new cls_persona();
        $rs = $persona->vcedula($post['cedula']);
        if (mysqli_num_rows($rs) > 0) {
            $respuesta = json_encode(array(
                "estado" => true,
                "mensaje" => "Cédula ya registrada en el sistema"
            ));
        } else {
            $respuesta = json_encode(array(
                "estado" => false,
                "mensaje" => "Cédula disponible para registro"
            ));
        }
        echo $respuesta;
    }

    // ACCIÓN 4: RECUPERAR / CAMBIAR CLAVE DIRECTO EN LA APP
    if ($post['accion'] == 'cclave') {
        $persona = new cls_persona();
        $ver = $persona->verificarCorreo($post['cedula'], $post['correo']);
        if (mysqli_num_rows($ver) > 0) {
            $rs = $persona->cclave($post['cedula'], $post['correo'], $post['clave']);
            if ($rs) {
                echo json_encode(array("estado" => true, "mensaje" => "Clave actualizada correctamente"));
            } else {
                echo json_encode(array("estado" => false, "mensaje" => "Error al actualizar la clave"));
            }
        } else {
            echo json_encode(array("estado" => false, "mensaje" => "La cédula o el correo no coinciden con ninguna cuenta"));
        }
    }
}
?>
