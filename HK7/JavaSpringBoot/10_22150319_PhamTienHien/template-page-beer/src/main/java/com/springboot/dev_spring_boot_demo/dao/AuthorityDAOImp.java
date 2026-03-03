package com.springboot.dev_spring_boot_demo.dao;

import com.springboot.dev_spring_boot_demo.entity.Authority;
import com.springboot.dev_spring_boot_demo.entity.AuthorityId;
import jakarta.persistence.EntityManager;
import jakarta.persistence.Query;
import jakarta.persistence.TypedQuery;
import jakarta.transaction.Transactional;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Repository;

import java.util.List;

@Repository
public class AuthorityDAOImp implements AuthorityDAO {
    private EntityManager em;
    
    @Autowired
    public AuthorityDAOImp(EntityManager em) {
        this.em = em;
    }

    @Override
    public List<Authority> findAll() {
        TypedQuery<Authority> query = em.createQuery("from Authority", Authority.class);
        return query.getResultList();
    }
    
    @Override
    public List<Authority> findByUsername(String username) {
        TypedQuery<Authority> query = em.createQuery(
            "from Authority where username = :username", Authority.class);
        query.setParameter("username", username);
        return query.getResultList();
    }


    @Override
    public Authority findByUsernameAndAuthority(String username, String authority) {
        TypedQuery<Authority> query = em.createQuery(
            "from Authority where username = :username and authority = :authority", Authority.class);
        query.setParameter("username", username);
        query.setParameter("authority", authority);
        
        List<Authority> resultList = query.getResultList();
        return resultList.isEmpty() ? null : resultList.get(0);
    }

    @Override
    @Transactional
    public Authority save(Authority authority) {
        // Check if authority already exists with the same username and authority value
        Authority existing = findByUsernameAndAuthority(authority.getUsername(), authority.getAuthority());
        
        if (existing != null) {
            // If exists and something else changed (not part of PK), merge will update it
            return em.merge(authority);
        } else {
            // Otherwise it's a new authority
            em.persist(authority);
            return authority;
        }
    }

    @Override
    @Transactional
    public void deleteByUsernameAndAuthority(String username, String authority) {
        // Use JPQL delete for more reliable deletion
        Query query = em.createQuery(
            "DELETE FROM Authority a WHERE a.username = :username AND a.authority = :authority");
        query.setParameter("username", username);
        query.setParameter("authority", authority);
        query.executeUpdate();
    }
    
    @Override
    @Transactional
    public void deleteAllByUsername(String username) {
        Query query = em.createQuery(
            "DELETE FROM Authority a WHERE a.username = :username");
        query.setParameter("username", username);
        query.executeUpdate();
    }
}
