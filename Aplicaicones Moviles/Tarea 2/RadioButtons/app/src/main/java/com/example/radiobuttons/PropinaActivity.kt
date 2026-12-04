package com.example.radiobuttons

import android.os.Bundle
import android.widget.Button
import android.widget.EditText
import android.widget.RadioGroup
import android.widget.TextView
import androidx.activity.enableEdgeToEdge
import androidx.appcompat.app.AppCompatActivity
import androidx.core.view.ViewCompat
import androidx.core.view.WindowInsetsCompat

// Ejercicio 4: Calculadora de Propinas (10%, 15%, 20%) con RadioButtons
class PropinaActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContentView(R.layout.activity_propina)
        ViewCompat.setOnApplyWindowInsetsListener(findViewById(R.id.main)) { v, insets ->
            val systemBars = insets.getInsets(WindowInsetsCompat.Type.systemBars())
            v.setPadding(systemBars.left, systemBars.top, systemBars.right, systemBars.bottom)
            insets
        }

        val txtmonto = findViewById<EditText>(R.id.txt_monto)
        val rgporcentaje = findViewById<RadioGroup>(R.id.rg_porcentaje)
        val btncalcular = findViewById<Button>(R.id.btn_calcular)
        val lblresultado = findViewById<TextView>(R.id.lbl_resultado)
        val btnvolver = findViewById<Button>(R.id.btn_volver)

        btncalcular.setOnClickListener {
            // toDoubleOrNull() devuelve null si el texto está vacío o no es número
            val monto = txtmonto.text.toString().replace(",", ".").toDoubleOrNull()
            if (monto == null || monto <= 0) {
                txtmonto.error = "Ingrese un monto válido mayor a 0"
                lblresultado.text = ""
                return@setOnClickListener
            }

            val porcentaje = when (rgporcentaje.checkedRadioButtonId) {
                R.id.rb_10 -> 10
                R.id.rb_15 -> 15
                else -> 20
            }

            val propina = monto * porcentaje / 100
            val total = monto + propina

            lblresultado.text = "Monto de la cuenta: $" + "%.2f".format(monto) + "\n" +
                    "Propina ($porcentaje %): $" + "%.2f".format(propina) + "\n" +
                    "TOTAL A PAGAR: $" + "%.2f".format(total)
        }

        btnvolver.setOnClickListener { finish() }
    }
}
