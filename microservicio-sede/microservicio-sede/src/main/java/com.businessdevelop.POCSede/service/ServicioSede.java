package com.businessdevelop.POCSede.service;

import com.businessdevelop.POCSede.model.Sede;
import com.businessdevelop.POCSede.repository.SedeRepository;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;


import java.util.List;

@Service
@Transactional
public class ServicioSede {

    private final SedeRepository sedeRepository;

    public ServicioSede(SedeRepository sedeRepository) {
        this.sedeRepository = sedeRepository;
    }

    public List<Sede> listarTodas() {
        return sedeRepository.findAll();
    }

    public Sede guardar(Sede sede) {
        return sedeRepository.save(sede);
    }

    public void eliminar(Long id) {
        sedeRepository.deleteById(id);
    }

    public void eliminarPorNombre(String nombre) {
        sedeRepository.deleteByNombre(nombre);
    }

    public Sede buscarPorNombre(String nombre) {
        return sedeRepository.findByNombre(nombre);
    }

    public List<Sede> listarPorIdEvento(int idEvento) {
        return sedeRepository.findByIdEvento(idEvento);
    }

    public Sede buscarPorId(Long id) {
        return sedeRepository.findById(id).orElse(null);
    }

}

