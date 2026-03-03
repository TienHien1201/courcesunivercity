package com.springboot.dev_spring_boot_demo.controller;

import com.springboot.dev_spring_boot_demo.entity.Customer;
import com.springboot.dev_spring_boot_demo.service.CustomerService;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

@Controller

public class HomeController {
    private CustomerService customerService;
    public HomeController(CustomerService customerService){
        this.customerService = customerService;
    }
    @GetMapping("/")
    public String home(Model model){
//        List<Customer> students = customerService.findAll();
//        model.addAttribute("students",students);
        return "pages/home";
    }
    @GetMapping("/drinks")
    public String drinks(){
        return "pages/drinks";
    }
    @GetMapping("/about")
    public String about(){
        return "pages/about";
    }

    @GetMapping("/contact")
    public String contact(){
        return "pages/contact";
    }

}


//} @GetMapping("/detail-student")
//    public String detailStudent(@RequestParam("id") int id, Model model){
//        Student student= customerService.findById(id);
//        model.addAttribute("student", student);
//        return "detail-student";
//    }
//}



//package com.springboot.dev_spring_boot_demo.controller;
//
//import java.util.List;
//
//import org.springframework.stereotype.Controller;
//import org.springframework.ui.Model;
//import org.springframework.web.bind.annotation.GetMapping;
//import org.springframework.web.bind.annotation.RequestParam;
//
//@Controller
//public class HomeController {
//    private StudentService studentService;
//    public HomeController(StudentService studentService){
//        this.studentService=studentService;
//    }
//    @GetMapping("/shop")
//    public String shop(Model model){
//        List<Student> students = studentService.findAll();
//        model.addAttribute("students",students);
//        return "shop";
//    }
//    @GetMapping("/services")
//    public String services(){
//        return "services";
//    }
//    @GetMapping("/about-us")
//    public String about(){
//        return "about-us";
//    }
//    @GetMapping("/blog")
//    public String blog(){
//        return "blog";
//    }
//    @GetMapping("/contact-us")
//    public String contact(){
//        return "contact-us";
//    }
//    @GetMapping("/detail-student")
//    public String detailStudent(@RequestParam("id") int id, Model model){
//        Student student= studentService.findById(id);
//        model.addAttribute("student", student);
//        return "detail-student";
//    }
//}
