package com.springboot.dev_spring_boot_demo.controller;


import com.springboot.dev_spring_boot_demo.entiy.User;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;

import java.util.List;

@Controller
public class LoginController {
    @GetMapping("/")
    public String index()
    {
        return "index";
    }

    @GetMapping("/login")
    public String login(){
        return "login";
    }

    @GetMapping("/register")
    public String home(Model model){
        User user = new User();
        List<String> roles = List.of("ROLE_ADMIN", "ROLE_USER", "ROLE_MANAGER");
        model.addAttribute("roles", roles);
        model.addAttribute("user", user);
        return "/register";
    }
//    @GetMapping("/admin")
//    public String admin(){
//        return "admin";
//    }
//    @GetMapping("/system")
//    public String system(){
//        return "system";
//    }

    @GetMapping("/error")
    public String error(){
        return "/error";
    }
}
