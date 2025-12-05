package com.example.demo.Repositories;

import java.util.Optional;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

import com.example.demo.Models.ModelCurso;

import jakarta.transaction.Transactional;

@Repository
public interface IRepositoryCurso extends JpaRepository <ModelCurso, Long> {
    
    Optional<ModelCurso> findByNombre(String nombre);

    @Transactional
    void deleteByNombre(String nombre);
}
