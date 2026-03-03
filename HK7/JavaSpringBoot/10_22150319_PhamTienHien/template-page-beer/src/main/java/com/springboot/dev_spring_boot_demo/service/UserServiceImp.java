package com.springboot.dev_spring_boot_demo.service;


import com.springboot.dev_spring_boot_demo.dao.UserDAO;
import com.springboot.dev_spring_boot_demo.entity.User;
import org.springframework.stereotype.Service;

import java.util.List;

@Service
public class UserServiceImp implements UserService {
    private UserDAO userDAO;

    public UserServiceImp(UserDAO userDAO) {
        this.userDAO = userDAO;
    }

    @Override
    public User getUserByUsername(String username) {
        return userDAO.getUserByUsername(username);
    }

    @Override
    public List<User> getAllUsers() {
        return userDAO.getAllUsers();
    }

    @Override
    public User addUser(User user) {
        return userDAO.save(user);
    }

    @Override
    public User updateUser(User user) { return userDAO.updateUser(user);}

    @Override
    public void deleteUser(String username) {
        userDAO.delete(username);
    }
}
