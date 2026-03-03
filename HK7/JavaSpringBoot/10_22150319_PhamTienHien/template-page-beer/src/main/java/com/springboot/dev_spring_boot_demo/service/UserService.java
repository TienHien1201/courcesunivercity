package com.springboot.dev_spring_boot_demo.service;



import com.springboot.dev_spring_boot_demo.entity.User;

import java.util.List;

public interface UserService {
    User getUserByUsername(String username);
    List<User> getAllUsers();
    User addUser(User user);
    User updateUser(User user);
    void deleteUser(String username);
}
