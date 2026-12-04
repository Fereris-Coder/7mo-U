package com.example.radiobuttons

import android.graphics.Color
import android.os.Bundle
import android.widget.Button
import android.widget.EditText
import android.widget.RadioGroup
import android.widget.TextView
import android.widget.Toast
import androidx.activity.enableEdgeToEdge
import androidx.appcompat.app.AppCompatActivity
import androidx.core.view.ViewCompat
import androidx.core.view.WindowInsetsCompat

// Ejercicio 1: Encuesta de Satisfacción con RadioButtons
class EncuestaActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContentView(R.layout.activity_encuesta)
        ViewCompat.setOnApplyWindowInsetsListener(findViewById(R.id.main)) { v, insets ->
            val systemBars = insets.getInsets(WindowInsetsCompat.Type.systemBars())
            v.setPadding(systemBars.left, systemBars.top, systemBars.right, systemBars.bottom)
            insets
        }

        val rgcalificacion = findViewById<RadioGroup>(R.id.rg_calificacion)
        val txtcomentario = findViewById<EditText>(R.id.txt_comentario)
        val btnenviar = findViewById<Button>(R.id.btn_enviar)
        val lblresumen = findViewById<TextView>(R.id.lbl_resumen)
        val btnvolver = findViewById<Button>(R.id.btn_volver)

        btnenviar.setOnClickListener {
            // Si no hay ningún RadioButton marcado, checkedRadioButtonId devuelve -1
            if (rgcalificacion.checkedRadioButtonId == -1) {
                Toast.makeText(this, "Seleccione una calificación", Toast.LENGTH_SHORT).show()
                return@setOnClickListener
            }

            // Según el RadioButton marcado obtenemos calificación, estrellas y mensaje
            val calificacion = when (rgcalificacion.checkedRadioButtonId) {
                R.id.rb_excelente -> "Excelente"
                R.id.rb_bueno -> "Bueno"
                R.id.rb_regular -> "Regular"
                else -> "Malo"
            }
            val estrellas = when (calificacion) {
                "Excelente" -> "★★★★"
                "Bueno" -> "★★★☆"
                "Regular" -> "★★☆☆"
                else -> "★☆☆☆"
            }
            val mensaje = when (calificacion) {
                "Excelente", "Bueno" -> "¡Gracias! Nos alegra que le haya gustado el servicio."
                "Regular" -> "Gracias, trabajaremos para mejorar."
                else -> "Lamentamos su experiencia, revisaremos el caso."
            }
            val comentario = txtcomentario.text.toString().ifBlank { "Sin comentario" }

            lblresumen.text = "RESUMEN DE LA ENCUESTA\n\n" +
                    "Calificación: $calificacion  $estrellas\n" +
                    "Comentario: $comentario\n\n" +
                    mensaje

            // Color del resumen según la calificación
            lblresumen.setTextColor(
                when (calificacion) {
                    "Excelente", "Bueno" -> Color.rgb(46, 125, 50)
                    "Regular" -> Color.rgb(239, 108, 0)
                    else -> Color.rgb(198, 40, 40)
                }
            )
        }

        btnvolver.setOnClickListener { finish() }
    }
}
