package com.springboot.dev_spring_boot_demo.entity;

import jakarta.persistence.*;
import java.io.Serializable;

@Entity
@Table(name = "authorities")
public class Authority implements Serializable {
    
    @Id
    @Column(name = "username")
    private String username;
    
    @Id
    @Column(name = "authority")
    private String authority;
    
    @ManyToOne
    @JoinColumn(name = "username", referencedColumnName = "username", insertable = false, updatable = false)
    private User user;
    
    // Default constructor
    public Authority() {}
    
    // Constructor with fields
    public Authority(String username, String authority) {
        this.username = username;
        this.authority = authority;
    }
    
    // Getters and Setters
    public String getUsername() {
        return username;
    }

    public void setUsername(String username) {
        this.username = username;
    }

    public String getAuthority() {
        return authority;
    }

    public void setAuthority(String authority) {
        this.authority = authority;
    }
    
    public User getUser() {
        return user;
    }

    public void setUser(User user) {
        this.user = user;
    }
    
    @Override
    public String toString() {
        return "Authority [username=" + username + ", authority=" + authority + "]";
    }
}
