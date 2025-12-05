package com.example.demo.Controllers;


import java.util.List;
import java.util.Optional;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.CrossOrigin;
import org.springframework.web.bind.annotation.DeleteMapping;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.PutMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

import com.example.demo.Models.ModelCurso;
import com.example.demo.Service.ServiceCurso;

@RestController
@CrossOrigin(origins = "*")
@RequestMapping("/curso")
public class ControllerCurso {

    @Autowired
    private ServiceCurso cursoService;

    @GetMapping
    public List<ModelCurso> getCursos() {
        return cursoService.getAllCursos();
    }

    @GetMapping("/{id}")
    public ResponseEntity<ModelCurso> getCursoById(@PathVariable Long id) {
        Optional<ModelCurso> curso = cursoService.getCursoById(id);
        return curso.map(ResponseEntity::ok)
        .orElseGet(() -> ResponseEntity.notFound().build());
    }

    @PostMapping
    public ModelCurso createCurso(@RequestBody ModelCurso curso) {
        return cursoService.saveCurso(curso);
    }

    @PutMapping("/{id}")
    public ResponseEntity<ModelCurso> updateCurso(@PathVariable Long id, @RequestBody ModelCurso curso) {
        Optional<ModelCurso> cursOptional = cursoService.getCursoById(id);
        if (cursOptional.isPresent()) {
            ModelCurso cursoActualizado = cursOptional.get();
            cursoActualizado.setNombre(curso.getNombre());
            cursoActualizado.setDescripcion(curso.getDescripcion());
            cursoActualizado.setCreditos(curso.getCreditos());
            cursoActualizado.setFechaInicio(curso.getFechaInicio());
            cursoActualizado.setFechaFin(curso.getFechaFin());

            ModelCurso updatedCurso = cursoService.saveCurso(cursoActualizado);
            return ResponseEntity.ok(updatedCurso);
        } else {
            return ResponseEntity.notFound().build();
        }
    }

    @DeleteMapping("/{id}")
    public ResponseEntity<Void> deleteCurso(@PathVariable Long id) {
        Optional<ModelCurso> cursoOptional = cursoService.getCursoById(id);
        if (cursoOptional.isPresent()) {
            cursoService.deleteCurso(id);
            return ResponseEntity.noContent().build();
        } else {
            return ResponseEntity.notFound().build();
        }
    }

    //Elimina un curso por su nombre.
    //http://localhost:10101/curso/nombre?nombre={Nombre del curso}
    @DeleteMapping("/nombre")
    public ResponseEntity<String> eliminarCursoPorNombre(@RequestParam String nombre) {
        
        boolean eliminado = cursoService.eliminarCursoPorNombre(nombre);
        
        if (eliminado) {
            // Retorna 200 OK con un mensaje de éxito
            return ResponseEntity.ok("Curso con nombre '" + nombre + "' eliminado exitosamente.");
        } else {
            // Retorna 404 Not Found si no se encontró el curso
            return ResponseEntity.status(HttpStatus.NOT_FOUND).body("Curso con nombre '" + nombre + "' no encontrado para eliminar.");
        }
    }
    





}
