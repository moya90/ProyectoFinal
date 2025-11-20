package com.businessdevelop.POCSede.repository;

import com.businessdevelop.POCSede.model.Sede;
import org.springframework.data.jpa.repository.JpaRepository;

import java.util.List;

public interface SedeRepository extends JpaRepository<Sede, Long> {
    void deleteByNombre(String nombre); //
    Sede findByNombre(String nombre);
    List<Sede> findByIdEvento(int idEvento);

}
