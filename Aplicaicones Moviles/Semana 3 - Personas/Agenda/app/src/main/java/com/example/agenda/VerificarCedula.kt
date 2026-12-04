package com.example.agenda

import android.graphics.Color
import android.os.Bundle
import android.widget.Button
import android.widget.EditText
import android.widget.TextView
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import com.android.volley.Request
import com.android.volley.toolbox.JsonObjectRequest
import com.android.volley.toolbox.Volley
import org.json.JSONException
import org.json.JSONObject

class VerificarCedula : AppCompatActivity() {

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_verificar_cedula)

        // 1. Mapeo de vistas con IDs claros
        val txtCedula = findViewById<EditText>(R.id.txt_cedula)
        val btnVerificar = findViewById<Button>(R.id.btn_verificar)
        val txtResultado = findViewById<TextView>(R.id.txt_resultado)

        // 2. Evento del botón Verificar
        btnVerificar.setOnClickListener {
            val cedula = txtCedula.text.toString().trim()

            // 3. Validación estricta de 10 dígitos antes de enviar
            if (cedula.length != 10) {
                txtResultado.text = "⚠️ La cédula debe tener exactamente 10 dígitos"
                txtResultado.setTextColor(Color.parseColor("#DC2626")) // Rojo
                Toast.makeText(this, "Ingrese exactamente 10 dígitos", Toast.LENGTH_SHORT).show()
                return@setOnClickListener
            }

            // 4. Configuración de URL del Web Service
            // 10.0.2.2 es la IP para acceder a localhost/XAMPP desde el emulador de Android Studio
            val url = "http://10.0.2.2/ws26/persona.php"

            val datos = JSONObject()
            datos.put("accion", "vcedula")
            datos.put("cedula", cedula)

            // 5. Inicializar cola de Volley
            val rq = Volley.newRequestQueue(this)

            // 6. Petición POST con Volley
            val jsor = JsonObjectRequest(
                Request.Method.POST,
                url,
                datos,
                { response ->
                    try {
                        // 7. Interpretación del campo estado (true = ya existe, false = disponible)
                        val estado = response.getBoolean("estado")
                        val mensaje = response.getString("mensaje")

                        if (estado) {
                            txtResultado.text = "❌ $mensaje"
                            txtResultado.setTextColor(Color.parseColor("#DC2626")) // Rojo
                            Toast.makeText(applicationContext, "Cédula no disponible", Toast.LENGTH_SHORT).show()
                        } else {
                            txtResultado.text = "✅ $mensaje"
                            txtResultado.setTextColor(Color.parseColor("#16A34A")) // Verde
                            Toast.makeText(applicationContext, "Cédula disponible para registro", Toast.LENGTH_SHORT).show()
                        }
                    } catch (e: JSONException) {
                        txtResultado.text = "Error al procesar la respuesta del servidor"
                        txtResultado.setTextColor(Color.parseColor("#EA580C"))
                    }
                },
                { error ->
                    // 8. Manejo de error de red
                    txtResultado.text = "Error de red: Verifique la conexión al servidor"
                    txtResultado.setTextColor(Color.parseColor("#DC2626"))
                    Toast.makeText(applicationContext, "Fallo de conexión: ${error.message}", Toast.LENGTH_LONG).show()
                }
            )

            // 9. Encolar la petición en Volley
            rq.add(jsor)
        }
    }
}
