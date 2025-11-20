package com.businessdevelop.POCEvento.controller;

import com.businessdevelop.POCEvento.model.EventoDeportivo;
import com.businessdevelop.POCEvento.model.Jugador;
import com.businessdevelop.POCEvento.repository.JugadorRepository;
import com.businessdevelop.POCEvento.servicio.ServicioEvento;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.server.ResponseStatusException;

import java.util.List;
import java.util.Map;
import java.util.Optional;

@RestController
@RequestMapping("/api/jugadores")
public class ControladorJugador {

    @Autowired
    private JugadorRepository jugadorRepository;

    @Autowired
    private ServicioEvento servicioEvento;


    @PostMapping("/crearjugador")
    public ResponseEntity<Jugador> crearJugador(@RequestBody Jugador jugador) {
        System.out.println("Jugador recibido: " + jugador);
        System.out.println("Evento recibido: " + jugador.getEvento());

        if (jugador.getEvento() == null || jugador.getEvento().getIdEvento() == 0) {
            throw new ResponseStatusException(HttpStatus.BAD_REQUEST, "ID de evento inválido o nulo");
        }

        EventoDeportivo evento = servicioEvento.buscarPorId(jugador.getEvento().getIdEvento());
        if (evento == null) {
            throw new ResponseStatusException(HttpStatus.BAD_REQUEST, "Evento con ID " + jugador.getEvento().getIdEvento() + " no existe");
        }

        jugador.setEvento(evento);
        Jugador creado = jugadorRepository.save(jugador);
        return ResponseEntity.status(HttpStatus.CREATED).body(creado);
    }


    @GetMapping("/evento/{idEvento}")
    public ResponseEntity<List<Jugador>> buscarPorEvento(@PathVariable int idEvento) {
        EventoDeportivo evento = servicioEvento.buscarPorId(idEvento);
        if (evento == null) {
            return ResponseEntity.status(HttpStatus.BAD_REQUEST).body(null);
        }

        List<Jugador> jugadores = jugadorRepository.findByEventoIdEvento(idEvento);
        if (jugadores.isEmpty()) {
            return ResponseEntity.status(HttpStatus.NOT_FOUND).body(null);
        }

        return ResponseEntity.ok(jugadores);
    }



    @DeleteMapping("/{id}")
    public ResponseEntity<Void> eliminarJugador(@PathVariable Long id) {
        Optional<Jugador> jugador = jugadorRepository.findById(id);
        if (jugador.isPresent()) {
            jugadorRepository.deleteById(id);
            return ResponseEntity.ok().build();
        } else {
            return ResponseEntity.notFound().build();
        }
    }

    @PostMapping("/filtrar")
    public ResponseEntity<List<Jugador>> filtrarJugadores(@RequestBody Map<String, String> filtros) {
        String nombre = filtros.get("nombre");
        String equipo = filtros.get("equipo");

        List<Jugador> resultado;

        if (nombre != null && !nombre.isEmpty()) {
            resultado = jugadorRepository.findByNombreContainingIgnoreCase(nombre);
        } else if (equipo != null && !equipo.isEmpty()) {
            resultado = jugadorRepository.findByEquipoContainingIgnoreCase(equipo);
        } else {
            resultado = jugadorRepository.findAll();
        }

        return resultado.isEmpty()
                ? ResponseEntity.noContent().build()
                : ResponseEntity.ok(resultado);
    }






    @PutMapping("/{id}")
    public ResponseEntity<Jugador> actualizarJugador(@PathVariable Long id, @RequestBody Jugador jugador) {
        Optional<Jugador> existente = jugadorRepository.findById(id);
        if (existente.isPresent()) {
            jugador.setId(id);

            int idEvento = jugador.getEvento().getIdEvento();
            EventoDeportivo evento = servicioEvento.buscarPorId(idEvento);
            if (evento == null) {
                return ResponseEntity.status(HttpStatus.BAD_REQUEST).body(null);
            }

            jugador.setEvento(evento);
            return ResponseEntity.ok(jugadorRepository.save(jugador));
        } else {
            return ResponseEntity.notFound().build();
        }

    }
}


