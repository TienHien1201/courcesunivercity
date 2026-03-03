package com.springboot.dev_spring_boot_demo.service;

import com.springboot.dev_spring_boot_demo.dao.AuthorityDAO;
import com.springboot.dev_spring_boot_demo.entity.Authority;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.util.List;

@Service
public class AuthorityServiceImpl implements AuthorityService {

    private AuthorityDAO authorityDAO;

    @Autowired
    public AuthorityServiceImpl(AuthorityDAO authorityDAO) {
        this.authorityDAO = authorityDAO;
    }

    @Override
    public List<Authority> findAll() {
        return authorityDAO.findAll();
    }

    @Override
    public List<Authority> findByUsername(String username) {
        return authorityDAO.findByUsername(username);
    }

    @Override
    public Authority findByUsernameAndAuthority(String username, String authority) {
        return authorityDAO.findByUsernameAndAuthority(username, authority);
    }

    @Override
    public Authority save(Authority authority) {
        return authorityDAO.save(authority);
    }

    @Override
    public void deleteByUsernameAndAuthority(String username, String authority) {
        authorityDAO.deleteByUsernameAndAuthority(username, authority);
    }

    @Override
    public void deleteAllByUsername(String username) {
        authorityDAO.deleteAllByUsername(username);
    }
}
