package com.springboot.dev_spring_boot_demo.entiy;

import jakarta.persistence.*;

import java.math.BigDecimal;

@Entity
@Table(name = "sanpham")
public class Product {
    
    @Id
    @Column(name = "id")
    private int code;
    

    @Column(name = "ten")
    private String name;
    

    @Column(name = "mota")
    private String description;
    
    @Column(name = "noidung")
    private String content;
    

    @Column(name = "gia")
    private BigDecimal price;
    
    // Default constructor
    public Product() {}
    
    // Constructor with fields
    public Product(int code, String name, String description, String content, BigDecimal price) {
        this.code = code;
        this.name = name;
        this.description = description;
        this.content = content;
        this.price = price;
    }
    
    // Getters and Setters
    public int getCode() {
        return code;
    }

    public void setCode(int code) {
        this.code = code;
    }

    public String getName() {
        return name;
    }

    public void setName(String name) {
        this.name = name;
    }

    public String getDescription() {
        return description;
    }

    public void setDescription(String description) {
        this.description = description;
    }

    public String getContent() {
        return content;
    }

    public void setContent(String content) {
        this.content = content;
    }

    public BigDecimal getPrice() {
        return price;
    }

    public void setPrice(BigDecimal price) {
        this.price = price;
    }
    
    @Override
    public String toString() {
        return "Product [code=" + code + ", name=" + name + ", description=" + description + 
               ", content=" + content + ", price=" + price + "]";
    }
}
