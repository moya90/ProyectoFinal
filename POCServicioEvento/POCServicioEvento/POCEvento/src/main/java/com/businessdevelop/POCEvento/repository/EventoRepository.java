package com.businessdevelop.POCEvento.repository;

import com.businessdevelop.POCEvento.model.EventoDeportivo;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.List;

public interface EventoRepository extends JpaRepository<EventoDeportivo, Integer> {
    List<EventoDeportivo> findByNombreContaining(String nombre);
    List<EventoDeportivo> findByNombreContainingIgnoreCase(String nombre);
    List<EventoDeportivo> findByCiudad(String ciudad);
    List<EventoDeportivo> findByTipoDeporte(String tipoDeporte);
    List<EventoDeportivo> findByCiudadAndTipoDeporte(String ciudad, String tipoDeporte);

}

