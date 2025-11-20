package com.businessdevelop.POCEvento.servicio;

import com.businessdevelop.POCEvento.model.Jugador;
import com.businessdevelop.POCEvento.repository.JugadorRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.util.List;
import java.util.Optional;

@Service
public class ServicioJugador {

    @Autowired
    private JugadorRepository jugadorRepository;

    public Optional<Jugador> buscarPorId(Long id) {
        return jugadorRepository.findById(id);
    }

    public Jugador actualizar(Jugador jugador) {
        return jugadorRepository.save(jugador);
    }

    public Jugador crear(Jugador jugador) {
        return jugadorRepository.save(jugador);
    }

    public List<Jugador> listar() {
        return jugadorRepository.findAll();
    }

    public List<Jugador> listarPorEvento(int idEvento) {
        return jugadorRepository.findByEventoIdEvento(idEvento);
    }
    public List<Jugador> filtrarPorNombreOEquipo(String nombre, String equipo) {
        if (nombre != null && !nombre.isEmpty()) {
            return jugadorRepository.findByNombreContainingIgnoreCase(nombre);
        } else if (equipo != null && !equipo.isEmpty()) {
            return jugadorRepository.findByEquipoContainingIgnoreCase(equipo);
        } else {
            return jugadorRepository.findAll(); // si no hay filtros, devuelve todos
        }
    }



}
