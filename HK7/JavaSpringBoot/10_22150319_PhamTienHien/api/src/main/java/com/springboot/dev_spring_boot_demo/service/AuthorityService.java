package com.springboot.dev_spring_boot_demo.service;



import com.springboot.dev_spring_boot_demo.entiy.Authority;

import java.util.List;

public interface AuthorityService {
    List<Authority> getAuthoritiesByUsername(String username);
    Authority getAuthorityByUsernameAndAuthority(String username, String authority);
    List<Authority> getAllAuthorities();
    Authority addAuthority(Authority authority);
    Authority updateAuthority(Authority authority);
    void deleteAuthorityByUsernameAndAuthority(String username, String authority);
    void deleteAuthoritiesByUsername(String username);
}
