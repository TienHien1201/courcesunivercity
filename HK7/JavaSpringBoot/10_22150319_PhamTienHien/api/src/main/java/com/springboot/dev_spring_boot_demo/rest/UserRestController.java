package com.springboot.dev_spring_boot_demo.rest;


import com.springboot.dev_spring_boot_demo.entiy.User;
import com.springboot.dev_spring_boot_demo.service.UserService;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/api")
public class UserRestController {
    private UserService userService;

    public UserRestController(UserService userService) {
        this.userService = userService;
    }

    @GetMapping("/users")
    public List<User> getUsers() {
        return userService.getAllUsers();
    }

    @GetMapping("/users/{username}")
    public User getUser(@PathVariable String username) {
        return userService.getUserByUsername(username);
    }

    @PostMapping("/users")
    public User addUser(@RequestBody User user) {
        // Note: For User we don't set a default username as it's required and user-provided
        return userService.addUser(user);
    }

    @PutMapping("/users/{username}")
    public User updateUser(@PathVariable String username, @RequestBody User user) {
        // Ensure the username in the path matches the username in the user object
        user.setUsername(username);
        return userService.updateUser(user);
    }

    @DeleteMapping("/users/{username}")
    public String deleteUser(@PathVariable String username) {
        userService.deleteUser(username);
        return "Delete success user with username= " + username;
    }
}
