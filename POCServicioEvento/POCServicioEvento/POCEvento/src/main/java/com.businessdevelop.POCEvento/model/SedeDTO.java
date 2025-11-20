package com.businessdevelop.POCEvento.model;

public class SedeDTO {

    private String nombre;      // Nombre de la sede
    private String direccion;   // Dirección física
    private String telefono;    // Teléfono de contacto
    private int idEvento;       // 🔗 ID del evento al que pertenece

    public SedeDTO() {
    }

    public SedeDTO(String nombre, String direccion, String telefono, int idEvento) {
        this.nombre = nombre;
        this.direccion = direccion;
        this.telefono = telefono;
        this.idEvento = idEvento;
    }

    // Getters y setters
    public String getNombre() {
        return nombre;
    }

    public void setNombre(String nombre) {
        this.nombre = nombre;
    }

    public String getDireccion() {
        return direccion;
    }

    public void setDireccion(String direccion) {
        this.direccion = direccion;
    }

    public String getTelefono() {
        return telefono;
    }

    public void setTelefono(String telefono) {
        this.telefono = telefono;
    }

    public int getIdEvento() {
        return idEvento;
    }

    public void setIdEvento(int idEvento) {
        this.idEvento = idEvento;
    }
}
