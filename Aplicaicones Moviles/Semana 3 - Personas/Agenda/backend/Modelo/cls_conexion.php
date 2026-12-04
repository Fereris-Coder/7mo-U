<?php
class cls_conexion
{
    private $host = "localhost";
    private $usuario = "root";
    private $clave = "";
    private $bd = "db_agenda24";
    public $con;

    public function conectar()
    {
        // En MAMP la clave de root suele ser 'root' o vacía ''
        $this->con = @mysqli_connect($this->host, $this->usuario, $this->clave, $this->bd);
        if (!$this->con) {
            $this->clave = "root";
            $this->con = mysqli_connect($this->host, $this->usuario, $this->clave, $this->bd);
        }
        if (!$this->con) {
            die("Error de conexión: " . mysqli_connect_error());
        }
        mysqli_set_charset($this->con, "utf8mb4");
        return $this->con;
    }
}
?>
