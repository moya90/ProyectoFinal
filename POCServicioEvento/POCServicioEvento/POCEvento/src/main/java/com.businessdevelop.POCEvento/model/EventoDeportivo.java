package com.businessdevelop.POCEvento.model;

import com.fasterxml.jackson.annotation.JsonFormat;
import com.fasterxml.jackson.annotation.JsonIgnore;
import jakarta.persistence.*;
import lombok.Data;
import lombok.NoArgsConstructor;


import java.time.LocalDate;
import java.util.List;

@Data
@NoArgsConstructor
@Entity

public class EventoDeportivo {

    @Id
    @Column(name = "id")  // 👈 Esto conecta 'idEvento' con la columna 'id'
    private int idEvento;

    private String nombre;
    private String ciudad;
    private int asistentes;
    private String tipoDeporte;

    @JsonFormat(pattern = "yyyy-MM-dd")
    private LocalDate fecha;

    private double valorEntrada;

    @JsonIgnore
    @OneToMany(mappedBy = "evento", cascade = CascadeType.ALL)
    private List<Jugador> jugadores;



    public double calcularValor() {
        return valorEntrada * asistentes;
    }
}


