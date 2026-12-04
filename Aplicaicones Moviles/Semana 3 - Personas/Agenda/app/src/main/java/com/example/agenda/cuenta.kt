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

class cuenta : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_cuenta)

        val txtci = findViewById<EditText>(R.id.txt_cedula)
        val txtnom = findViewById<EditText>(R.id.txt_nombre)
        val txtape = findViewById<EditText>(R.id.txt_apellido)
        val txtcor = findViewById<EditText>(R.id.txt_correo)
        val txtcla = findViewById<EditText>(R.id.txt_clave)
        val btnreg = findViewById<Button>(R.id.btn_registrar)

        btnreg.setOnClickListener {
            val cedula = txtci.text.toString().trim()
            val nombre = txtnom.text.toString().trim()
            val apellido = txtape.text.toString().trim()
            val correo = txtcor.text.toString().trim()
            val clave = txtcla.text.toString()

            // 1. Validar cédula de exactamente 10 dígitos
            if (cedula.length != 10 || !cedula.all { it.isDigit() }) {
                Toast.makeText(
                    this,
                    "Error: La cédula debe tener exactamente 10 dígitos numéricos",
                    Toast.LENGTH_LONG
                ).show()
                txtci.requestFocus()
                return@setOnClickListener
            }

            // 2. Validar nombre y apellido no vacíos
            if (nombre.isEmpty() || apellido.isEmpty()) {
                Toast.makeText(
                    this,
                    "Error: Debe ingresar nombre y apellido",
                    Toast.LENGTH_LONG
                ).show()
                return@setOnClickListener
            }

            // 3. Validar formato de email válido
            if (correo.isEmpty() || !Patterns.EMAIL_ADDRESS.matcher(correo).matches()) {
                Toast.makeText(
                    this,
                    "Error: Ingrese un correo electrónico válido",
                    Toast.LENGTH_LONG
                ).show()
                txtcor.requestFocus()
                return@setOnClickListener
            }

            // 4. Validar contraseña mínimo 8 caracteres
            if (clave.length < 8) {
                Toast.makeText(
                    this,
                    "Error: La contraseña debe tener mínimo 8 caracteres",
                    Toast.LENGTH_LONG
                ).show()
                txtcla.requestFocus()
                return@setOnClickListener
            }

            // 5. Si todas las validaciones pasan, enviar al Web Service con Volley
            val url = "http://10.0.2.2/ws26/persona.php"

            val datos = JSONObject()
            datos.put("accion", "crear")
            datos.put("cedula", cedula)
            datos.put("nombre", nombre)
            datos.put("apellido", apellido)
            datos.put("clave", clave)
            datos.put("correo", correo)

            val rq = Volley.newRequestQueue(this)
            val jsor = JsonObjectRequest(
                Request.Method.POST,
                url,
                datos,
                { respuesta ->
                    try {
                        if (respuesta.getBoolean("estado")) {
                            Toast.makeText(
                                applicationContext,
                                "✅ " + respuesta.getString("mensaje"),
                                Toast.LENGTH_LONG
                            ).show()
                            finish()
                        } else {
                            Toast.makeText(
                                applicationContext,
                                "❌ " + respuesta.getString("mensaje"),
                                Toast.LENGTH_LONG
                            ).show()
                        }
                    } catch (e: JSONException) {
                        Toast.makeText(applicationContext, "Error JSON: ${e.message}", Toast.LENGTH_LONG).show()
                    }
                },
                { error ->
                    Toast.makeText(
                        applicationContext,
                        "Error de red: ${error.message}",
                        Toast.LENGTH_LONG
                    ).show()
                }
            )
            rq.add(jsor)
        }
    }
}
