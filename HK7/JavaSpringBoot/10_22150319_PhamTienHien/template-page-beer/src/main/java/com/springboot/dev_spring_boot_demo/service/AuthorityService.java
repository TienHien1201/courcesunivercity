package com.springboot.dev_spring_boot_demo.service;

import com.springboot.dev_spring_boot_demo.entity.Authority;
import java.util.List;

public interface AuthorityService {
    List<Authority> findAll();
    List<Authority> findByUsername(String username);
    Authority findByUsernameAndAuthority(String username, String authority);
    Authority save(Authority authority);
    void deleteByUsernameAndAuthority(String username, String authority);
    void deleteAllByUsername(String username);
}
