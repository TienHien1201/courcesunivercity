package com.springboot.dev_spring_boot_demo.controller;

import org.springframework.stereotype.Controller;
import org.springframework.web.bind.annotation.GetMapping;

@Controller
public class LoginController {

    @GetMapping("/login")
    public String login(){
        return "pages/login";
    }
//    @GetMapping("/home")
//    public String home(){
//        return "home";
//    }
    @GetMapping("/admin")
    public String admin(){
        return "pages/admin";
    }
    @GetMapping("/system")
    public String system(){
        return "pages/system";
    }
    @GetMapping("/error")
    public String error(){
        return "error";
    }
}
