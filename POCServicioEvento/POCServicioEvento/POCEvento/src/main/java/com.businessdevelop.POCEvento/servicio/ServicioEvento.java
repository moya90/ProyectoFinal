package com.businessdevelop.POCEvento.servicio;

import com.businessdevelop.POCEvento.model.EventoDeportivo;
import com.businessdevelop.POCEvento.repository.EventoRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.stereotype.Service;
import org.springframework.web.server.ResponseStatusException;

import java.util.List;

@Service
public class ServicioEvento {

    @Autowired
    private EventoRepository eventoRepository;

    public ResponseEntity<List<EventoDeportivo>> listarEventos() {
        return ResponseEntity.ok(eventoRepository.findAll());
    }

    public EventoDeportivo buscarPorId(int idEvento) {
        return eventoRepository.findById(idEvento).orElse(null);
    }


    public EventoDeportivo guardarEvento(EventoDeportivo evento) {
        return eventoRepository.save(evento);
    }

    public EventoDeportivo actualizarEvento(int idEvento, EventoDeportivo evento) {
        if (!eventoRepository.existsById(idEvento)) {
            throw new ResponseStatusException(HttpStatus.NOT_FOUND, "Evento con ID " + idEvento + " no existe");
        }

        evento.setIdEvento(idEvento);
        return eventoRepository.save(evento);
    }



    public void eliminarEvento(int idEvento) {
        if (!eventoRepository.existsById(idEvento)) {
            throw new ResponseStatusException(HttpStatus.NOT_FOUND, "Evento con ID " + idEvento + " no existe");
        }
        eventoRepository.deleteById(idEvento);
    }



    public List<EventoDeportivo> filtrarPorParametros(String ciudad, String tipoDeporte) {
        if (ciudad != null && !ciudad.isBlank() && tipoDeporte != null && !tipoDeporte.isBlank()) {
            return eventoRepository.findByCiudadAndTipoDeporte(ciudad, tipoDeporte);
        } else if (ciudad != null && !ciudad.isBlank()) {
            return eventoRepository.findByCiudad(ciudad);
        } else if (tipoDeporte != null && !tipoDeporte.isBlank()) {
            return eventoRepository.findByTipoDeporte(tipoDeporte);
        } else {
            return eventoRepository.findAll();
        }
    }
}



