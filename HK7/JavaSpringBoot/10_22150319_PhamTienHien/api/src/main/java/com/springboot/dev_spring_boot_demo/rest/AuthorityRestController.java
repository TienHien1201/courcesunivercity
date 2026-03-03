package com.springboot.dev_spring_boot_demo.rest;


import com.springboot.dev_spring_boot_demo.entiy.Authority;

import com.springboot.dev_spring_boot_demo.service.AuthorityService;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/api")
public class AuthorityRestController {
    private AuthorityService authorityService;

    public AuthorityRestController(AuthorityService authorityService) {
        this.authorityService = authorityService;
    }

    @GetMapping("/authorities")
    public List<Authority> getAllAuthorities() {
        return authorityService.getAllAuthorities();
    }

    @GetMapping("/authorities/username/{username}")
    public List<Authority> getAuthoritiesByUsername(@PathVariable String username) {
        return authorityService.getAuthoritiesByUsername(username);
    }

    @GetMapping("/authorities/{username}/{authority}")
    public Authority getAuthority(@PathVariable String username, @PathVariable String authority) {
        return authorityService.getAuthorityByUsernameAndAuthority(username, authority);
    }

    @PostMapping("/authorities")
    public Authority addAuthority(@RequestBody Authority authority) {
        return authorityService.addAuthority(authority);
    }

    @PutMapping("/authorities/{username}/{authority}")
    public Authority updateAuthority(
            @PathVariable String username, 
            @PathVariable String authority,
            @RequestBody Authority authorityDetail) {
        
        // Ensure the parameters in the URL match the authority being updated
        authorityDetail.setUsername(username);
        authorityDetail.setAuthority(authority);
        
        return authorityService.updateAuthority(authorityDetail);
    }

    @DeleteMapping("/authorities/{username}/{authority}")
    public String deleteAuthority(@PathVariable String username, @PathVariable String authority) {
        authorityService.deleteAuthorityByUsernameAndAuthority(username, authority);
        return "Deleted authority: " + authority + " for user: " + username;
    }

    @DeleteMapping("/authorities/username/{username}")
    public String deleteAuthoritiesByUsername(@PathVariable String username) {
        authorityService.deleteAuthoritiesByUsername(username);
        return "Deleted all authorities for user: " + username;
    }
}
