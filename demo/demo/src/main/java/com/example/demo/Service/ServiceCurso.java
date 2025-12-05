package com.example.demo.Service;

import java.util.List;
import java.util.Optional;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import com.example.demo.Models.ModelCurso;
import com.example.demo.Repositories.IRepositoryCurso;

import jakarta.transaction.Transactional;

   
@Service
public class ServiceCurso {

    @Autowired
    private IRepositoryCurso cursoRepository;

    public List<ModelCurso> getAllCursos() {
        return cursoRepository.findAll();
    }

    public Optional<ModelCurso> getCursoById(Long id) {
        return cursoRepository.findById(id);
    }

    public ModelCurso saveCurso(ModelCurso curso) {
        return cursoRepository.save(curso);
    }

    public void deleteCurso(Long id) {
        cursoRepository.deleteById(id);
    }

    //Elimina un curso por su nombre.
    /**
     * @param nombre
     * @return 
     */
    @Transactional
    public boolean eliminarCursoPorNombre(String nombre) {
        
        Optional<ModelCurso> cursoOptional = cursoRepository.findByNombre(nombre);
        
        if (cursoOptional.isPresent()) {
            cursoRepository.deleteByNombre(nombre);
            return true;
        }
        
        return false;
    }
   
}
