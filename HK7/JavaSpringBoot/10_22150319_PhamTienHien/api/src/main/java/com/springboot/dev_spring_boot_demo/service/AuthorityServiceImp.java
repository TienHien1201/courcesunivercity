package com.springboot.dev_spring_boot_demo.service;


import com.springboot.dev_spring_boot_demo.dao.AuthorityDAO;
import com.springboot.dev_spring_boot_demo.entiy.Authority;
import org.springframework.stereotype.Service;

import java.util.List;

@Service
public class AuthorityServiceImp implements AuthorityService {
    private AuthorityDAO authorityDAO;

    public AuthorityServiceImp(AuthorityDAO authorityDAO) {
        this.authorityDAO = authorityDAO;
    }

    @Override
    public List<Authority> getAuthoritiesByUsername(String username) {
        return authorityDAO.getAuthoritiesByUsername(username);
    }

    @Override
    public List<Authority> getAllAuthorities() {
        return authorityDAO.getAllAuthorities();
    }

    @Override
    public Authority addAuthority(Authority authority) {
        return null;
    }


    @Override
    public Authority updateAuthority(Authority authority) {
        return authorityDAO.updateAuthority(authority);
    }

    @Override
    public void deleteAuthoritiesByUsername(String username) {
        authorityDAO.deleteByUsername(username);
    }

    @Override
    public Authority getAuthorityByUsernameAndAuthority(String username, String authority) {
        return authorityDAO.getAuthorityByUsernameAndAuthority(username, authority);
    }

    @Override
    public void deleteAuthorityByUsernameAndAuthority(String username, String authority) {
        authorityDAO.deleteByUsernameAndAuthority(username, authority);
    }
}
