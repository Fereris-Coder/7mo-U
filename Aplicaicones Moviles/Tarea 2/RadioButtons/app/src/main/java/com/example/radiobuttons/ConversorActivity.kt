package com.example.radiobuttons

import android.os.Bundle
import android.view.View
import android.widget.Button
import android.widget.EditText
import android.widget.RadioGroup
import android.widget.TextView
import androidx.activity.enableEdgeToEdge
import androidx.appcompat.app.AppCompatActivity
import androidx.core.view.ViewCompat
import androidx.core.view.WindowInsetsCompat

// Ejercicio 5: Conversor de Unidades (longitud, peso, temperatura) con RadioButtons
class ConversorActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContentView(R.layout.activity_conversor)
        ViewCompat.setOnApplyWindowInsetsListener(findViewById(R.id.main)) { v, insets ->
            val systemBars = insets.getInsets(WindowInsetsCompat.Type.systemBars())
            v.setPadding(systemBars.left, systemBars.top, systemBars.right, systemBars.bottom)
            insets
        }

        val rgtipo = findViewById<RadioGroup>(R.id.rg_tipo)
        val txtmetros = findViewById<EditText>(R.id.txt_metros)
        val txtkg = findViewById<EditText>(R.id.txt_kg)
        val txtcelsius = findViewById<EditText>(R.id.txt_celsius)
        val btnconvertir = findViewById<Button>(R.id.btn_convertir)
        val lblresultado = findViewById<TextView>(R.id.lbl_resultado)
        val btnvolver = findViewById<Button>(R.id.btn_volver)

        // Se ejecuta cada vez que el usuario cambia de RadioButton:
        // mostramos SOLO el campo de entrada que corresponde a la conversión elegida
        rgtipo.setOnCheckedChangeListener { _, checkedId ->
            txtmetros.visibility = if (checkedId == R.id.rb_longitud) View.VISIBLE else View.GONE
            txtkg.visibility = if (checkedId == R.id.rb_peso) View.VISIBLE else View.GONE
            txtcelsius.visibility = if (checkedId == R.id.rb_temperatura) View.VISIBLE else View.GONE
            btnconvertir.visibility = View.VISIBLE
            lblresultado.text = ""
        }

        btnconvertir.setOnClickListener {
            when (rgtipo.checkedRadioButtonId) {
                R.id.rb_longitud -> {
                    val m = txtmetros.text.toString().replace(",", ".").toDoubleOrNull()
                    if (m == null) { txtmetros.error = "Ingrese un valor"; return@setOnClickListener }
                    lblresultado.text = "LONGITUD: " + "%.2f".format(m) + " m equivalen a:\n" +
                            "• " + "%.2f".format(m * 100) + " centímetros\n" +
                            "• " + "%.4f".format(m / 1000) + " kilómetros\n" +
                            "• " + "%.2f".format(m * 3.28084) + " pies\n" +
                            "• " + "%.2f".format(m * 39.3701) + " pulgadas"
                }
                R.id.rb_peso -> {
                    val kg = txtkg.text.toString().replace(",", ".").toDoubleOrNull()
                    if (kg == null) { txtkg.error = "Ingrese un valor"; return@setOnClickListener }
                    lblresultado.text = "PESO: " + "%.2f".format(kg) + " kg equivalen a:\n" +
                            "• " + "%.2f".format(kg * 1000) + " gramos\n" +
                            "• " + "%.2f".format(kg * 2.20462) + " libras\n" +
                            "• " + "%.2f".format(kg * 35.274) + " onzas"
                }
                R.id.rb_temperatura -> {
                    val c = txtcelsius.text.toString().replace(",", ".").toDoubleOrNull()
                    if (c == null) { txtcelsius.error = "Ingrese un valor"; return@setOnClickListener }
                    val f = c * 9 / 5 + 32
                    val k = c + 273.15
                    lblresultado.text = "TEMPERATURA: " + "%.2f".format(c) + " °C equivalen a:\n" +
                            "• " + "%.2f".format(f) + " °F (Fahrenheit)\n" +
                            "• " + "%.2f".format(k) + " K (Kelvin)"
                }
            }
        }

        btnvolver.setOnClickListener { finish() }
    }
}
