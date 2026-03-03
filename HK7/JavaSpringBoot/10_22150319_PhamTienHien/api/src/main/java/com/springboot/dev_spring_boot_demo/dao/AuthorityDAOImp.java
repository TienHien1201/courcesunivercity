package com.springboot.dev_spring_boot_demo.dao;


import com.springboot.dev_spring_boot_demo.entiy.Authority;
import jakarta.persistence.EntityManager;
import jakarta.persistence.Query;
import jakarta.persistence.TypedQuery;
import jakarta.transaction.Transactional;
import org.springframework.stereotype.Repository;

import java.util.List;

@Repository
public class AuthorityDAOImp implements AuthorityDAO {

    private EntityManager em;
    
    public AuthorityDAOImp(EntityManager em) {
        this.em = em;
    }

    @Override
    public List<Authority> getAuthoritiesByUsername(String username) {
        TypedQuery<Authority> query = em.createQuery(
            "from Authority where username = :username", Authority.class);
        query.setParameter("username", username);
        return query.getResultList();
    }

    @Override
    public Authority getAuthorityByUsernameAndAuthority(String username, String authority) {
        TypedQuery<Authority> query = em.createQuery(
            "from Authority where username = :username and authority = :authority", Authority.class);
        query.setParameter("username", username);
        query.setParameter("authority", authority);
        List<Authority> result = query.getResultList();
        return result.isEmpty() ? null : result.get(0);
    }

    @Override
    public List<Authority> getAllAuthorities() {
        TypedQuery<Authority> query = em.createQuery("from Authority", Authority.class);
        return query.getResultList();
    }

    @Override
    @Transactional
    public Authority save(Authority authority) {
        return em.merge(authority);
    }

    @Override
    @Transactional
    public Authority updateAuthority(Authority authority) {
        // Check if the authority exists
        Authority existingAuthority = getAuthorityByUsernameAndAuthority(
            authority.getUsername(), authority.getAuthority());
        
        if (existingAuthority == null) {
            throw new RuntimeException("Authority with username=" + authority.getUsername() + 
                                      " and authority=" + authority.getAuthority() + " not found");
        }
        return em.merge(authority);
    }

    @Override
    @Transactional
    public void deleteByUsername(String username) {
        List<Authority> authorities = getAuthoritiesByUsername(username);
        for (Authority authority : authorities) {
            em.remove(authority);
        }
    }

    @Override
    @Transactional
    public void deleteByUsernameAndAuthority(String username, String authority) {
        Query query = em.createQuery(
                "DELETE FROM Authority a WHERE a.username = :username AND a.authority = :authority");
        query.setParameter("username", username);
        query.setParameter("authority", authority);
        int deletedCount = query.executeUpdate();
        if (deletedCount == 0) {
            throw new RuntimeException("Không tìm thấy Authority với username=" + username + " và authority=" + authority);
        }
    }
}
