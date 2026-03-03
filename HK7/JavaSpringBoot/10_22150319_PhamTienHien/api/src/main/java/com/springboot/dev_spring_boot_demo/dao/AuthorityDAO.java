package com.springboot.dev_spring_boot_demo.dao;



import com.springboot.dev_spring_boot_demo.entiy.Authority;

import java.util.List;

public interface AuthorityDAO {
    List<Authority> getAuthoritiesByUsername(String username);
    Authority getAuthorityByUsernameAndAuthority(String username, String authority);
    List<Authority> getAllAuthorities();
    Authority save(Authority authority);
    Authority updateAuthority(Authority authority);
    void deleteByUsernameAndAuthority(String username, String authority);
    void deleteByUsername(String username);
}
