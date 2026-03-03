package com.springboot.dev_spring_boot_demo.controller;

import java.util.List;

import com.springboot.dev_spring_boot_demo.entity.Customer;
import com.springboot.dev_spring_boot_demo.service.CustomerService;
import org.springframework.stereotype.Controller;
import org.springframework.web.bind.annotation.*;
import org.springframework.ui.Model;

@Controller
@RequestMapping("/admin/customers")
public class CustomerController {

    private CustomerService customerService;

    public CustomerController(CustomerService customerService) {
        this.customerService = customerService;
    }

    @GetMapping("/list-customer")
    public String listCustomer(Model model) {
        List<Customer> customers = customerService.findAll();
        model.addAttribute("customers", customers);
        return "admin/customer/list-customer";
    }

    @GetMapping("/add-customer")
    public String addCustomer(Model model) {
        Customer customer = new Customer();
        model.addAttribute("customer", customer);
        return "admin/customer/insert-customer";
    }

    @GetMapping("/edit-customer")
    public String updateCustomer(@RequestParam("id") int id, Model model) {
        Customer customer = customerService.findById(id);
        model.addAttribute("customer", customer);
        return "admin/customer/update-customer";
    }

    @GetMapping("/delete-customer")
    public String deleteCustomer(@RequestParam("id") int id) {
        customerService.deleteById(id);
        return "redirect:list-customer";
    }

    @PostMapping("/save-customer")
    public String saveCustomer(@ModelAttribute("customer") Customer customer) {
        customerService.save(customer);
        return "redirect:list-customer";
    }
}