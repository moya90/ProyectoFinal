package com.businessdevelop.POCSede.model;

import jakarta.persistence.*;
import lombok.Getter;
import lombok.Setter;


@Entity
public class Sede {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    @Getter
    private long id;

    // Setters
    // Getters y setters
    @Setter
    @Getter
    private String nombre;
    @Setter
    @Getter
    private String direccion;
    @Setter
    @Getter
    private String telefono;
    private int idEvento;


}


