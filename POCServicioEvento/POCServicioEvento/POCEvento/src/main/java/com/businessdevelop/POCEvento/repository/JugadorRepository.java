package com.businessdevelop.POCEvento.repository;

import com.businessdevelop.POCEvento.model.Jugador;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;
import org.springframework.stereotype.Service;

import java.util.List;

@Repository
public interface JugadorRepository extends JpaRepository<Jugador, Long> {
    List<Jugador> findByEventoIdEvento(Integer idEvento);
    List<Jugador> findByNombreContainingIgnoreCase(String nombre);
    List<Jugador> findByEquipoContainingIgnoreCase(String equipo);


    @Service
    class ServicioJugador {

        @Autowired
        private JugadorRepository jugadorRepository;

        public Jugador guardarJugador(Jugador jugador) {
            return jugadorRepository.save(jugador);
        }

        public List<Jugador> listarPorEvento(int idEvento) {
            return jugadorRepository.findByEventoIdEvento(idEvento);
        }



    }
}

