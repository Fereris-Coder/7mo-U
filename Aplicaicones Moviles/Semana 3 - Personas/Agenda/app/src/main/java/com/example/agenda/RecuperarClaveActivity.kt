package com.example.agenda

import android.os.Bundle
import android.util.Patterns
import android.widget.Button
import android.widget.EditText
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import com.android.volley.Request
import com.android.volley.toolbox.JsonObjectRequest
import com.android.volley.toolbox.Volley
import org.json.JSONException
import org.json.JSONObject

class RecuperarClaveActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_recuperar_clave)

        val txtCedula = findViewById<EditText>(R.id.txt_rec_cedula)
        val txtCorreo = findViewById<EditText>(R.id.txt_rec_correo)
        val txtNuevaClave = findViewById<EditText>(R.id.txt_rec_nueva_clave)
        val btnActualizar = findViewById<Button>(R.id.btn_actualizar_clave)

        btnActualizar.setOnClickListener {
            val cedula = txtCedula.text.toString().trim()
            val correo = txtCorreo.text.toString().trim()
            val nuevaClave = txtNuevaClave.text.toString()

            if (cedula.length != 10 || !cedula.all { it.isDigit() }) {
                Toast.makeText(this, "Error: La cédula debe tener 10 dígitos", Toast.LENGTH_LONG).show()
                return@setOnClickListener
            }
            if (correo.isEmpty() || !Patterns.EMAIL_ADDRESS.matcher(correo).matches()) {
                Toast.makeText(this, "Error: Ingrese un correo electrónico válido", Toast.LENGTH_LONG).show()
                return@setOnClickListener
            }
            if (nuevaClave.length < 8) {
                Toast.makeText(this, "Error: La nueva clave debe tener mínimo 8 caracteres", Toast.LENGTH_LONG).show()
                return@setOnClickListener
            }

            val url = "http://10.0.2.2/ws26/persona.php"
            val datos = JSONObject()
            datos.put("accion", "cclave")
            datos.put("cedula", cedula)
            datos.put("correo", correo)
            datos.put("clave", nuevaClave)

            val rq = Volley.newRequestQueue(this)
            val jsor = JsonObjectRequest(
                Request.Method.POST,
                url,
                datos,
                { response ->
                    try {
                        val estado = response.getBoolean("estado")
                        val mensaje = response.getString("mensaje")
                        Toast.makeText(applicationContext, mensaje, Toast.LENGTH_LONG).show()
                        if (estado) {
                            finish()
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
