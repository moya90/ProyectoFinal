package com.businessdevelop.POCEvento.servicio;

import com.businessdevelop.POCEvento.model.SedeDTO;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.stereotype.Service;
import org.springframework.web.client.RestTemplate;

import java.util.Arrays;
import java.util.List;

@Service
public class ServicioSedeRemoto {

    @Autowired
    private RestTemplate restTemplate;

    private final String BASE_URL = "http://localhost:8092/api/sedes"; // ajusta el puerto si es necesario

    public void crearSedeParaEvento(SedeDTO sede) {
        restTemplate.postForEntity(BASE_URL + "/crear_sede", sede, Void.class);
    }

    public List<SedeDTO> obtenerSedesPorEvento(int idEvento) {
        ResponseEntity<SedeDTO[]> response = restTemplate.getForEntity(BASE_URL + "/por_evento/" + idEvento, SedeDTO[].class);
        return Arrays.asList(response.getBody());
    }
}
