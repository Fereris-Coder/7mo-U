package com.example.radiobuttons

import android.os.Bundle
import android.widget.Button
import android.widget.RadioGroup
import android.widget.TextView
import android.widget.Toast
import androidx.activity.enableEdgeToEdge
import androidx.appcompat.app.AppCompatActivity
import androidx.core.view.ViewCompat
import androidx.core.view.WindowInsetsCompat

// Ejercicio 3: Quiz de opción múltiple con RadioButtons y puntaje final
class QuizActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContentView(R.layout.activity_quiz)
        ViewCompat.setOnApplyWindowInsetsListener(findViewById(R.id.main)) { v, insets ->
            val systemBars = insets.getInsets(WindowInsetsCompat.Type.systemBars())
            v.setPadding(systemBars.left, systemBars.top, systemBars.right, systemBars.bottom)
            insets
        }

        val rgp1 = findViewById<RadioGroup>(R.id.rg_p1)
        val rgp2 = findViewById<RadioGroup>(R.id.rg_p2)
        val rgp3 = findViewById<RadioGroup>(R.id.rg_p3)
        val rgp4 = findViewById<RadioGroup>(R.id.rg_p4)
        val rgp5 = findViewById<RadioGroup>(R.id.rg_p5)
        val btncalificar = findViewById<Button>(R.id.btn_calificar)
        val btnreiniciar = findViewById<Button>(R.id.btn_reiniciar)
        val lblpuntaje = findViewById<TextView>(R.id.lbl_puntaje)
        val btnvolver = findViewById<Button>(R.id.btn_volver)

        // Lista de preguntas: cada RadioGroup con el id de su respuesta correcta
        val preguntas = listOf(
            rgp1 to R.id.rb_p1_a,   // Kotlin
            rgp2 to R.id.rb_p2_b,   // RadioGroup
            rgp3 to R.id.rb_p3_c,   // Intent
            rgp4 to R.id.rb_p4_a,   // AndroidManifest.xml
            rgp5 to R.id.rb_p5_b    // checkedRadioButtonId
        )

        btncalificar.setOnClickListener {
            // Validamos que todas las preguntas tengan una respuesta
            if (preguntas.any { it.first.checkedRadioButtonId == -1 }) {
                Toast.makeText(this, "Responda todas las preguntas", Toast.LENGTH_SHORT).show()
                return@setOnClickListener
            }

            var puntaje = 0
            val detalle = mutableListOf<String>()
            preguntas.forEachIndexed { i, (grupo, correcta) ->
                if (grupo.checkedRadioButtonId == correcta) {
                    puntaje++
                    detalle.add("Pregunta ${i + 1}: ✔ Correcta")
                } else {
                    detalle.add("Pregunta ${i + 1}: ✘ Incorrecta")
                }
            }

            val nota = puntaje * 2   // sobre 10
            val mensaje = when {
                puntaje == 5 -> "¡Excelente! Dominas el tema."
                puntaje >= 3 -> "¡Bien! Pero puedes mejorar."
                else -> "Necesitas repasar los contenidos."
            }

            lblpuntaje.text = "PUNTAJE FINAL: $puntaje / ${preguntas.size}  (Nota: $nota/10)\n\n" +
                    detalle.joinToString("\n") + "\n\n" + mensaje
        }

        btnreiniciar.setOnClickListener {
            preguntas.forEach { it.first.clearCheck() }   // desmarca todos los RadioButtons
            lblpuntaje.text = ""
        }

        btnvolver.setOnClickListener { finish() }
    }
}
