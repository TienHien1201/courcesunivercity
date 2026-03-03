package com.springboot.dev_spring_boot_demo.dao;





import com.springboot.dev_spring_boot_demo.entity.User;

import java.util.List;

public interface UserDAO {
    User getUserByUsername(String username);
    List<User> getAllUsers();
    User save(User user);
    User updateUser(User user);
    void delete(String username);
}
