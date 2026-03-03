package com.springboot.dev_spring_boot_demo.controller;

import com.springboot.dev_spring_boot_demo.entity.Authority;
import com.springboot.dev_spring_boot_demo.service.AuthorityService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@Controller
@RequestMapping("/system/authorities")
public class AuthController {

    private AuthorityService authorityService;

    @Autowired
    public AuthController(AuthorityService authorityService) {
        this.authorityService = authorityService;
    }

    @GetMapping("/list-authorities")
    public String listAuthorities(Model model) {
        List<Authority> authorities = authorityService.findAll();
        model.addAttribute("authorities", authorities);
        return "system/authority/list-authorities";
    }

    @GetMapping("/add-authorities")
    public String addAuthority(Model model) {
        Authority authority = new Authority();
        model.addAttribute("authority", authority);
        return "system/authority/add-authority";
    }

    @GetMapping("/edit-authorities")
    public String editAuthority(@RequestParam("username") String username,
                                @RequestParam("authority") String authority,
                                Model model) {
        Authority authorityObj = authorityService.findByUsernameAndAuthority(username, authority);
        if (authorityObj == null) {
            return "redirect:list-authorities";
        }
        
        // Store original values to handle update
        model.addAttribute("originalUsername", username);
        model.addAttribute("originalAuthority", authority);
        model.addAttribute("authority", authorityObj);
        return "system/authority/edit-authority";
    }

    @PostMapping("/save-authorities")
    public String saveAuthority(
            @ModelAttribute("authority") Authority authority,
            @RequestParam(value = "originalUsername", required = false) String originalUsername,
            @RequestParam(value = "originalAuthority", required = false) String originalAuthority) {
        
        // If we have original values and either username or authority has changed
        if (originalUsername != null && originalAuthority != null && 
            (!originalUsername.equals(authority.getUsername()) || 
             !originalAuthority.equals(authority.getAuthority()))) {
            
            // Delete the old record and create a new one
            authorityService.deleteByUsernameAndAuthority(originalUsername, originalAuthority);
        }
        
        authorityService.save(authority);
        return "redirect:list-authorities";
    }

    @GetMapping("/delete")
    public String deleteAuthority(@RequestParam("username") String username, 
                                 @RequestParam("authority") String authority) {
        authorityService.deleteByUsernameAndAuthority(username, authority);
        return "redirect:list-authorities";
    }
    
    @GetMapping("/user-authorities")
    public String userAuthorities(@RequestParam("username") String username, Model model) {
        List<Authority> authorities = authorityService.findByUsername(username);
        model.addAttribute("authorities", authorities);
        model.addAttribute("username", username);
        return "system/authority/user-authorities";
    }
}
