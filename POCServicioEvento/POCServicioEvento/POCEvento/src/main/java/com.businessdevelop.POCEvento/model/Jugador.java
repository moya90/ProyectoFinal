package com.businessdevelop.POCEvento.model;

import jakarta.persistence.*;
import lombok.Data;
import lombok.NoArgsConstructor;

@Data
@NoArgsConstructor
@Entity
public class Jugador {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    private String nombre;
    private int edad;
    private double altura;
    private double peso;
    private String equipo;

    @ManyToOne
    @JoinColumn(name = "evento_id", referencedColumnName = "id")
    private EventoDeportivo evento;
}



