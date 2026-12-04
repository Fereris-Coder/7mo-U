<?php
header('Content-Type: application/json; charset=utf-8');
header('Access-Control-Allow-Origin: *');
require_once 'Modelo/cls_conexion.php';

$post = json_decode(file_get_contents('php://input'), true);

if (isset($post['accion'])) {
    $conex = new cls_conexion();
    $cn = $conex->conectar();

    // ACCIÓN 1: LISTAR CONTACTOS (por persona si viene cod_persona)
    if ($post['accion'] == 'listar') {
        if (!empty($post['cod_persona'])) {
            $codPersona = mysqli_real_escape_string($cn, $post['cod_persona']);
            $sql = "SELECT cod_contacto, nom_contacto, ape_contacto, telefono_contacto, email_contacto FROM contacto WHERE persona_cod_persona = '$codPersona' ORDER BY cod_contacto DESC";
        } else {
            $sql = "SELECT cod_contacto, nom_contacto, ape_contacto, telefono_contacto, email_contacto FROM contacto ORDER BY cod_contacto DESC";
        }
        $rs = mysqli_query($cn, $sql);
        $lista = array();
        while ($row = mysqli_fetch_assoc($rs)) {
            $lista[] = array(
                "cod_contacto" => $row['cod_contacto'],
                "nom_contacto" => $row['nom_contacto'],
                "ape_contacto" => $row['ape_contacto'],
                "nombre"       => trim($row['nom_contacto'] . " " . $row['ape_contacto']),
                "telefono"     => $row['telefono_contacto'],
                "email"        => $row['email_contacto']
            );
        }
        echo json_encode(array("estado" => true, "contactos" => $lista));
    }

    // ACCIÓN 2: INSERTAR CONTACTO
    if ($post['accion'] == 'insertar') {
        $nom = mysqli_real_escape_string($cn, $post['nombre']);
        $ape = mysqli_real_escape_string($cn, $post['apellido']);
        $tel = mysqli_real_escape_string($cn, $post['telefono']);
        $ema = mysqli_real_escape_string($cn, $post['email']);
        $per = mysqli_real_escape_string($cn, $post['cod_persona']);

        $sql = sprintf(
            "INSERT INTO contacto (nom_contacto, ape_contacto, telefono_contacto, email_contacto, persona_cod_persona) VALUES ('%s', '%s', '%s', '%s', '%s')",
            $nom, $ape, $tel, $ema, $per
        );
        if (mysqli_query($cn, $sql)) {
            echo json_encode(array("estado" => true, "mensaje" => "Contacto agregado correctamente"));
        } else {
            echo json_encode(array("estado" => false, "mensaje" => "Error al agregar el contacto"));
        }
    }

    // ACCIÓN 3: ACTUALIZAR / EDITAR CONTACTO
    if ($post['accion'] == 'actualizar') {
        $cod = mysqli_real_escape_string($cn, $post['cod_contacto']);
        $nom = mysqli_real_escape_string($cn, $post['nombre']);
        $ape = mysqli_real_escape_string($cn, $post['apellido']);
        $tel = mysqli_real_escape_string($cn, $post['telefono']);
        $ema = mysqli_real_escape_string($cn, $post['email']);

        $sql = sprintf(
            "UPDATE contacto SET nom_contacto='%s', ape_contacto='%s', telefono_contacto='%s', email_contacto='%s' WHERE cod_contacto='%s'",
            $nom, $ape, $tel, $ema, $cod
        );
        if (mysqli_query($cn, $sql)) {
            echo json_encode(array("estado" => true, "mensaje" => "Contacto actualizado correctamente"));
        } else {
            echo json_encode(array("estado" => false, "mensaje" => "Error al actualizar el contacto"));
        }
    }

    // ACCIÓN 4: ELIMINAR CONTACTO
    if ($post['accion'] == 'eliminar') {
        $cod = mysqli_real_escape_string($cn, $post['cod_contacto']);
        $sql = sprintf("DELETE FROM contacto WHERE cod_contacto = '%s'", $cod);
        if (mysqli_query($cn, $sql)) {
            echo json_encode(array("estado" => true, "mensaje" => "Contacto eliminado correctamente"));
        } else {
            echo json_encode(array("estado" => false, "mensaje" => "Error al eliminar el contacto"));
        }
    }
}
?>
