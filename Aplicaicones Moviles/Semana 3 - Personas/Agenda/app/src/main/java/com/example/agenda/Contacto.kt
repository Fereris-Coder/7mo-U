package com.example.agenda

data class Contacto(
    val codContacto: String,
    var nomContacto: String,
    var apeContacto: String,
    var telefono: String,
    var email: String = ""
) {
    val nombreCompleto: String
        get() = "$nomContacto $apeContacto".trim()
}
