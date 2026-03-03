package com.springboot.dev_spring_boot_demo.dao;

import com.springboot.dev_spring_boot_demo.entity.Product;
import jakarta.persistence.EntityManager;
import jakarta.persistence.TypedQuery;
import jakarta.transaction.Transactional;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Repository;

import java.util.List;

@Repository
public class ProductDAOImp implements ProductDAO {
    private EntityManager em;
    
    @Autowired
    public ProductDAOImp(EntityManager em) {
        this.em = em;
    }

    @Override
    public List<Product> findAll() {
        TypedQuery<Product> query = em.createQuery("from Product", Product.class);
        return query.getResultList();
    }

    @Override
    public Product findById(int code) {
        return em.find(Product.class, code);
    }

    @Override
    @Transactional
    public Product save(Product product) {
        Product saved = em.merge(product);
        return saved;
    }

    @Override
    @Transactional
    public void deleteById(int code) {
        Product product = em.find(Product.class, code);
        if (product != null) {
            em.remove(product);
        }
    }
}
