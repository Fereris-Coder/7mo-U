package com.example.agenda

import android.content.Intent
import android.os.Bundle
import android.widget.Button
import android.widget.EditText
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import com.android.volley.Request
import com.android.volley.toolbox.JsonObjectRequest
import com.android.volley.toolbox.Volley
import org.json.JSONException
import org.json.JSONObject

class MainActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)

        val txtusu = findViewById<EditText>(R.id.txt_usuario)
        val txtcla = findViewById<EditText>(R.id.txt_clave)
        val btningresar = findViewById<Button>(R.id.btn_ingresar)
        val btnregistrar = findViewById<Button>(R.id.btn_registrar)
        val btnrecuperar = findViewById<Button>(R.id.btn_recuperar)

        // Navegar a Crear Cuenta
        btnregistrar.setOnClickListener {
            startActivity(Intent(this, cuenta::class.java))
        }

        // Navegar a Recuperar Clave
        btnrecuperar.setOnClickListener {
            startActivity(Intent(this, RecuperarClaveActivity::class.java))
        }

        // Login con Web Service y redirección a la ventana de Contactos
        btningresar.setOnClickListener {
            val usuario = txtusu.text.toString().trim()
            val clave = txtcla.text.toString()

            if (usuario.isEmpty() || clave.isEmpty()) {
                Toast.makeText(this, "Ingrese usuario y contraseña", Toast.LENGTH_SHORT).show()
                return@setOnClickListener
            }

            val url = "http://10.0.2.2/ws26/persona.php"
            val datos = JSONObject()
            datos.put("accion", "loggin")
            datos.put("usuario", usuario)
            datos.put("clave", clave)

            val rq = Volley.newRequestQueue(this)
            val jsor = JsonObjectRequest(
                Request.Method.POST,
                url,
                datos,
                { respuesta ->
                    try {
                        if (respuesta.getBoolean("estado")) {
                            val codigo = respuesta.getString("codigo")
                            val nombre = respuesta.optString("nombre", "")
                            Toast.makeText(applicationContext, "Bienvenido $nombre", Toast.LENGTH_SHORT).show()

                            val intent = Intent(this, ContactosActivity::class.java)
                            intent.putExtra("cod_persona", codigo)
                            intent.putExtra("nombre_persona", nombre)
                            startActivity(intent)
                        } else {
                            Toast.makeText(applicationContext, respuesta.getString("mensaje"), Toast.LENGTH_LONG).show()
                        }
                    } catch (e: JSONException) {
                        Toast.makeText(applicationContext, "Error JSON: ${e.message}", Toast.LENGTH_LONG).show()
                    }
                },
                { error ->
                    Toast.makeText(applicationContext, "Error de red: ${error.message}", Toast.LENGTH_LONG).show()
                }
            )
            rq.add(jsor)
        }
    }
}
