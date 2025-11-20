package com.businessdevelop.POCEvento.controller;

import com.businessdevelop.POCEvento.model.EventoDeportivo;
import com.businessdevelop.POCEvento.model.SedeDTO;
import com.businessdevelop.POCEvento.servicio.ServicioEvento;
import com.businessdevelop.POCEvento.servicio.ServicioSedeRemoto;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.http.HttpStatus;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/api/eventos")
public class ControladorEvento {

    @Autowired
    private ServicioEvento servicioEvento;

    @Autowired
    private ServicioSedeRemoto servicioSedeRemoto;

    @GetMapping("/healthCheck")
    public String healthCheck() {
        return "Status ok!";
    }

    @GetMapping("/status")
    public String status() {
        return "ok";
    }

    @PostMapping("/crear")
    public ResponseEntity<EventoDeportivo> crearEvento(@RequestBody EventoDeportivo evento) {
        EventoDeportivo creado = servicioEvento.guardarEvento(evento);
        return ResponseEntity.status(HttpStatus.CREATED).body(creado);
    }

    @GetMapping("/listar")
    public ResponseEntity<List<EventoDeportivo>> listarEventos() {
        return servicioEvento.listarEventos();
    }

    @GetMapping("/{id}")
    public ResponseEntity<EventoDeportivo> buscarPorId(@PathVariable int id) {
        EventoDeportivo evento = servicioEvento.buscarPorId(id);
        return evento != null ? ResponseEntity.ok(evento) : ResponseEntity.notFound().build();
    }

    @GetMapping("/filtrar")
    public ResponseEntity<List<EventoDeportivo>> filtrarEventos(
            @RequestParam(required = false) String ciudad,
            @RequestParam(required = false) String tipoDeporte) {

        List<EventoDeportivo> eventos = servicioEvento.filtrarPorParametros(ciudad, tipoDeporte);
        return ResponseEntity.ok(eventos);
    }

    @PutMapping("/actualizarEvento/{id}")
    public ResponseEntity<EventoDeportivo> actualizarEvento(@PathVariable int id, @RequestBody EventoDeportivo eventoActualizado) {
        eventoActualizado.setIdEvento(id);
        EventoDeportivo actualizado = servicioEvento.guardarEvento(eventoActualizado);
        return ResponseEntity.ok(actualizado);
    }

    @DeleteMapping("/{id}")
    public ResponseEntity<Void> eliminarEvento(@PathVariable int id) {
        servicioEvento.eliminarEvento(id);
        return ResponseEntity.noContent().build();
    }

    //  Agregar sede a un evento
    @PostMapping("/{id}/agregar_sede")
    public ResponseEntity<Void> agregarSede(@PathVariable int id, @RequestBody SedeDTO sede) {
        sede.setIdEvento(id);
        servicioSedeRemoto.crearSedeParaEvento(sede);
        return ResponseEntity.ok().build();
    }

    //  Listar sedes de un evento
    @GetMapping("/{id}/sedes")
    public ResponseEntity<List<SedeDTO>> listarSedes(@PathVariable int id) {
        List<SedeDTO> sedes = servicioSedeRemoto.obtenerSedesPorEvento(id);
        return ResponseEntity.ok(sedes);
    }
}

