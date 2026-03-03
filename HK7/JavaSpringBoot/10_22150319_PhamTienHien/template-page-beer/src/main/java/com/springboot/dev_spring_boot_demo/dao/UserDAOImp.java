package com.springboot.dev_spring_boot_demo.dao;


import com.springboot.dev_spring_boot_demo.entity.User;
import jakarta.persistence.EntityManager;
import jakarta.persistence.TypedQuery;
import jakarta.transaction.Transactional;
import org.springframework.stereotype.Repository;

import java.util.List;

@Repository
public class UserDAOImp implements UserDAO {

    private EntityManager em;
    
    public UserDAOImp(EntityManager em) {
        this.em = em;
    }

    @Override
    public User getUserByUsername(String username) {
        return em.find(User.class, username);
    }

    @Override
    public List<User> getAllUsers() {
        TypedQuery<User> query = em.createQuery("from User", User.class);
        return query.getResultList();
    }

    @Override
    @Transactional
    public User save(User user) {
        return em.merge(user);
    }

    @Override
    @Transactional
    public User updateUser(User user) {
        // First check if the user exists
        User existingUser = em.find(User.class, user.getUsername());
        if (existingUser == null) {
            throw new RuntimeException("User with username " + user.getUsername() + " not found");
        }
        return em.merge(user);
    }

    @Override
    @Transactional
    public void delete(String username) {
        em.remove(em.find(User.class, username));
    }
}
