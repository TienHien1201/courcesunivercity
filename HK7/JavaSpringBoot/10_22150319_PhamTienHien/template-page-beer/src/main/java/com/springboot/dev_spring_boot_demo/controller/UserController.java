package com.springboot.dev_spring_boot_demo.controller;

import com.springboot.dev_spring_boot_demo.entity.User;
import com.springboot.dev_spring_boot_demo.service.UserService;

import jakarta.validation.Valid;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.validation.BindingResult;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.servlet.mvc.support.RedirectAttributes;

import java.util.List;

@Controller
@RequestMapping("/system/users")
public class UserController {

    private UserService userService;

    @Autowired
    public UserController(UserService userService) {
        this.userService = userService;
    }

    @GetMapping("/list-user")
    public String listUsers(Model model) {
        List<User> users = userService.getAllUsers();
        model.addAttribute("users", users);
        return "system/user/list-user";
    }

    @GetMapping("/add-user")
    public String addUser(Model model) {
        User user = new User();
        // Set enabled to true by default for new users
        user.setEnabled(true);
        model.addAttribute("user", user);
        return "system/user/insert-user";
    }

    @GetMapping("/edit-user")
    public String updateUser(@RequestParam("username") String username, Model model) {
        User user = userService.getUserByUsername(username);
        model.addAttribute("user", user);
        return "system/user/update-user";
    }

    @GetMapping("/delete-user")
    public String deleteUser(@RequestParam("username") String username) {
        userService.deleteUser(username);
        return "redirect:list-user";
    }

    @PostMapping("/save-user")
    public String saveUser(@Valid @ModelAttribute("user") User user, 
                          BindingResult bindingResult, 
                          RedirectAttributes redirectAttributes) {
        
        // If validation has errors, return to the form
        if (bindingResult.hasErrors()) {
            return user.getUsername() != null && userService.getUserByUsername(user.getUsername()) != null ? 
                   "system/user/update-user" : "system/user/insert-user";
        }
        
        try {
            if (userService.getUserByUsername(user.getUsername()) != null) {
                userService.updateUser(user);
                redirectAttributes.addFlashAttribute("successMessage", "Người dùng đã được cập nhật thành công!");
            } else {
                userService.addUser(user);
                redirectAttributes.addFlashAttribute("successMessage", "Người dùng đã được thêm thành công!");
            }
            return "redirect:list-user";
        } catch (Exception e) {
            redirectAttributes.addFlashAttribute("errorMessage", "Lỗi: " + e.getMessage());
            return "redirect:list-user";
        }
    }
}
