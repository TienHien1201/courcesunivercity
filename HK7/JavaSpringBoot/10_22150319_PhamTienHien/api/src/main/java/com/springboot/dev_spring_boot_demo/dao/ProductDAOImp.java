package com.springboot.dev_spring_boot_demo.dao;


import com.springboot.dev_spring_boot_demo.entiy.Product;
import jakarta.persistence.EntityManager;
import jakarta.persistence.TypedQuery;
import jakarta.transaction.Transactional;
import org.springframework.stereotype.Repository;

import java.util.List;

@Repository
public class ProductDAOImp implements ProductDAO {

    private EntityManager em;
    
    public ProductDAOImp(EntityManager em) {
        this.em = em;
    }

    @Override
    public Product getProductByCode(int code) {
        return em.find(Product.class, code);
    }

    @Override
    public List<Product> getAllProducts() {
        TypedQuery<Product> query = em.createQuery("from Product", Product.class);
        return query.getResultList();
    }

    @Override
    @Transactional
    public Product save(Product product) {
        return em.merge(product);
    }

    @Override
    @Transactional
    public Product updateProduct(Product product) {
        // First check if the product exists
        Product existingProduct = em.find(Product.class, product.getCode());
        if (existingProduct == null) {
            throw new RuntimeException("Product with code " + product.getCode() + " not found");
        }
        return em.merge(product);
    }

    @Override
    @Transactional
    public void delete(int code) {
        em.remove(em.find(Product.class, code));
    }
}
