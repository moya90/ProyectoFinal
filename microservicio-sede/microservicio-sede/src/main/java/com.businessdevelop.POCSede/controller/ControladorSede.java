package com.businessdevelop.POCSede.controller;

import com.businessdevelop.POCSede.model.Sede;
import com.businessdevelop.POCSede.repository.SedeRepository;
import com.businessdevelop.POCSede.service.ServicioSede;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/api/sedes")
public class ControladorSede {

    private final ServicioSede servicioSede;

    public ControladorSede(ServicioSede servicioSede) {
        this.servicioSede = servicioSede;
    }

    @GetMapping("/listar_sede")
    public List<Sede> obtenerTodas() {
        return servicioSede.listarTodas();
    }

    @PostMapping("/crear_sede")
    public Sede crear(@RequestBody Sede sede) {
        System.out.println("Sede recibida: " + sede);
        return servicioSede.guardar(sede);
    }

    @GetMapping("/buscar_por_nombre")
    public ResponseEntity<Sede> buscarPorNombre(@RequestParam String nombre) {
        Sede sede = servicioSede.buscarPorNombre(nombre);
        return sede != null ? ResponseEntity.ok(sede) : ResponseEntity.notFound().build();
    }


    @PutMapping("/actualizar/{id}")
    public ResponseEntity<Sede> actualizarSede(@PathVariable Long id, @RequestBody Sede sedeActualizada) {
        Sede sedeExistente = servicioSede.buscarPorId(id);
        if (sedeExistente == null) {
            return ResponseEntity.notFound().build();
        }

        // Actualizamos solo los campos necesarios
        sedeExistente.setNombre(sedeActualizada.getNombre());
        sedeExistente.setDireccion(sedeActualizada.getDireccion());
        sedeExistente.setTelefono(sedeActualizada.getTelefono());
        sedeExistente.setTelefono(sedeActualizada.getTelefono());

        Sede actualizada = servicioSede.guardar(sedeExistente);
        return ResponseEntity.ok(actualizada);
    }





    @DeleteMapping("/eliminar_por_nombre")
    public ResponseEntity<Void> eliminarPorNombre(@RequestParam String nombre) {
        Sede sede = servicioSede.buscarPorNombre(nombre);
        if (sede != null) {
            servicioSede.eliminarPorNombre(nombre); // usa el servicio, no el repositorio directamente
            return ResponseEntity.noContent().build();
        } else {
            return ResponseEntity.notFound().build();
        }


    }
    @GetMapping("/por_evento/{idEvento}")
    public ResponseEntity<List<Sede>> listarPorEvento(@PathVariable int idEvento) {
        List<Sede> sedes = servicioSede.listarPorIdEvento(idEvento);
        return ResponseEntity.ok(sedes);
    }




}


