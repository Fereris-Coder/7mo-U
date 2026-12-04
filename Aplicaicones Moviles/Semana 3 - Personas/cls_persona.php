<?php
require_once 'Modelo/cls_conexion.php';

class cls_persona
{
    public function loggin($usu, $cla)
    {
        $conex = new cls_conexion();
        $cn = $conex->conectar();
        $sentencia = sprintf("SELECT * from persona where ci_persona='%s' and clave_persona='%s'", $usu, $cla);
        $rs = mysqli_query($cn, $sentencia);
        return $rs;
    }

    public function insert($cedula, $nombre, $apellido, $clave, $correo)
    {
        $conex = new cls_conexion();
        $cn = $conex->conectar();
        $sentencia = sprintf("INSERT INTO persona (ci_persona, nom_persona, ape_persona, clave_persona, correo_persona) values('%s','%s','%s','%s','%s')", $cedula, $nombre, $apellido, $clave, $correo);
        $rs = mysqli_query($cn, $sentencia);
        return $rs;
    }

    // Método para verificar si la cédula ya existe (Tarea Semana 3)
    public function vcedula($ci)
    {
        $conex = new cls_conexion();
        $cn = $conex->conectar();
        $sentencia = sprintf("SELECT * FROM persona WHERE ci_persona='%s'", $ci);
        $rs = mysqli_query($cn, $sentencia);
        return $rs;
    }
}
?>
