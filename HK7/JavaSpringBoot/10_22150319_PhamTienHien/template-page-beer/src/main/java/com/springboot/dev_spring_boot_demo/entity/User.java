package com.springboot.dev_spring_boot_demo.entity;

import jakarta.persistence.*;
import jakarta.validation.constraints.*;
import java.util.List;

@Entity
@Table(name = "users")
public class User {
    
    @Id
    @NotEmpty(message = "Tên đăng nhập không được để trống")
    @Size(min = 10, max = 50, message = "Tên đăng nhập phải có ít nhất 10 ký tự")
    @Pattern(regexp = ".*[a-zA-Z].*", message = "Tên đăng nhập phải chứa ít nhất một chữ cái")
    @Pattern(regexp = ".*\\d.*", message = "Tên đăng nhập phải chứa ít nhất một số")
    @Column(name = "username")
    private String username;
    
    @NotEmpty(message = "Mật khẩu không được để trống")
    @Size(min = 6, message = "Mật khẩu phải có ít nhất 6 ký tự")
    @Column(name = "password")
    private String password;
    
    @Column(name = "enabled")
    private boolean enabled;
    
    @OneToMany(mappedBy = "user", cascade = CascadeType.ALL, fetch = FetchType.EAGER)
    private List<Authority> authorities;
    
    // Default constructor
    public User() {}
    
    // Constructor with fields
    public User(String username, String password, boolean enabled) {
        this.username = username;
        this.password = password;
        this.enabled = enabled;
    }
    
    // Getters and Setters
    public String getUsername() {
        return username;
    }

    public void setUsername(String username) {
        this.username = username;
    }

    public String getPassword() {
        return password;
    }

    public void setPassword(String password) {
        this.password = password;
    }

    public boolean isEnabled() {
        return enabled;
    }

    public void setEnabled(boolean enabled) {
        this.enabled = enabled;
    }
    
    public List<Authority> getAuthorities() {
        return authorities;
    }

    public void setAuthorities(List<Authority> authorities) {
        this.authorities = authorities;
    }
    
    @Override
    public String toString() {
        return "User [username=" + username + ", enabled=" + enabled + "]";
    }
}
