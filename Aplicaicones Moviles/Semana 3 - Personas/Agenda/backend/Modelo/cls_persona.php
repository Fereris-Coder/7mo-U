<?php
require_once 'Modelo/cls_conexion.php';

class cls_persona
{
    public function loggin($usu, $cla)
    {
        $conex = new cls_conexion();
        $cn = $conex->conectar();
        $u = mysqli_real_escape_string($cn, $usu);
        $c = mysqli_real_escape_string($cn, $cla);
        $sentencia = sprintf("SELECT * FROM persona WHERE ci_persona='%s' AND clave_persona='%s'", $u, $c);
        return mysqli_query($cn, $sentencia);
    }

    public function insert($cedula, $nombre, $apellido, $clave, $correo)
    {
        $conex = new cls_conexion();
        $cn = $conex->conectar();
        $ci = mysqli_real_escape_string($cn, $cedula);
        $nom = mysqli_real_escape_string($cn, $nombre);
        $ape = mysqli_real_escape_string($cn, $apellido);
        $cla = mysqli_real_escape_string($cn, $clave);
        $cor = mysqli_real_escape_string($cn, $correo);
        $sentencia = sprintf(
            "INSERT INTO persona (ci_persona, nom_persona, ape_persona, clave_persona, correo_persona) VALUES ('%s','%s','%s','%s','%s')",
            $ci, $nom, $ape, $cla, $cor
        );
        return mysqli_query($cn, $sentencia);
    }

    public function vcedula($ci)
    {
        $conex = new cls_conexion();
        $cn = $conex->conectar();
        $c = mysqli_real_escape_string($cn, $ci);
        $sentencia = sprintf("SELECT * FROM persona WHERE ci_persona='%s'", $c);
        return mysqli_query($cn, $sentencia);
    }

    public function verificarCorreo($cedula, $correo)
    {
        $conex = new cls_conexion();
        $cn = $conex->conectar();
        $ci = mysqli_real_escape_string($cn, $cedula);
        $cor = mysqli_real_escape_string($cn, $correo);
        $sentencia = sprintf("SELECT cod_persona FROM persona WHERE ci_persona='%s' AND correo_persona='%s'", $ci, $cor);
        return mysqli_query($cn, $sentencia);
    }

    public function cclave($cedula, $correo, $nuevaClave)
    {
        $conex = new cls_conexion();
        $cn = $conex->conectar();
        $ci = mysqli_real_escape_string($cn, $cedula);
        $cor = mysqli_real_escape_string($cn, $correo);
        $cla = mysqli_real_escape_string($cn, $nuevaClave);
        $sentencia = sprintf(
            "UPDATE persona SET clave_persona='%s' WHERE ci_persona='%s' AND correo_persona='%s'",
            $cla, $ci, $cor
        );
        return mysqli_query($cn, $sentencia);
    }
}
?>
