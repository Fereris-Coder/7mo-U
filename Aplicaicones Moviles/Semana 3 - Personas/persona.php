<?php
header('Content-Type: application/json; charset=utf-8');
require_once 'Modelo/cls_persona.php';

// Decodificar el JSON enviado desde Android con Volley
$post = json_decode(file_get_contents('php://input'), true);

if (isset($post['accion'])) {

    // ACCIÓN 1: LOGIN
    if ($post['accion'] == 'loggin') {
        $persona = new cls_persona();
        $rs = $persona->loggin($post['usuario'], $post['clave']);
        if (mysqli_num_rows($rs) > 0) {
            $row = mysqli_fetch_assoc($rs);
            $respuesta = json_encode(array("estado" => true, "codigo" => $row['cod_persona']));
        } else {
            $respuesta = json_encode(array("estado" => false, "mensaje" => "Usuario o clave incorrecto"));
        }
        echo $respuesta;
    }

    // ACCIÓN 2: CREAR CUENTA
    if ($post['accion'] == 'crear') {
        $persona = new cls_persona();
        $rs = $persona->insert($post['cedula'], $post['nombre'], $post['apellido'], $post['clave'], $post['correo']);
        if ($rs) {
            $respuesta = json_encode(array("estado" => true, "mensaje" => "Cuenta creada satisfactoriamente"));
        } else {
            $respuesta = json_encode(array("estado" => false, "mensaje" => "Error al crear la cuenta"));
        }
        echo $respuesta;
    }

    // ACCIÓN 3: VERIFICAR CÉDULA (TAREA SEMANA 3)
    if ($post['accion'] == 'vcedula') {
        $persona = new cls_persona();
        $rs = $persona->vcedula($post['cedula']);
        
        // Si devuelve filas mayores a 0, la cédula ya existe
        if (mysqli_num_rows($rs) > 0) {
            $respuesta = json_encode(array(
                "estado" => true,
                "mensaje" => "Cédula ya registrada en el sistema"
            ));
        } else {
            // Si devuelve 0 filas, la cédula está disponible
            $respuesta = json_encode(array(
                "estado" => false,
                "mensaje" => "Cédula disponible para registro"
            ));
        }
        echo $respuesta;
    }
}
?>
