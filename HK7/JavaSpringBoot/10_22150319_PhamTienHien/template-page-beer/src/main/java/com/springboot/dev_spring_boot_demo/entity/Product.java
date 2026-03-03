package com.springboot.dev_spring_boot_demo.entity;

import jakarta.persistence.*;
import jakarta.validation.constraints.*;
import java.math.BigDecimal;

@Entity
@Table(name = "sanpham")
public class Product {
    
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    @Column(name = "id")
    private int code;
    
    @NotBlank(message = "Tên sản phẩm không được để trống")
    @Size(min = 15, message = "Tên sản phẩm phải có ít nhất 15 ký tự")
    @Column(name = "ten")
    private String name;
    
    @NotBlank(message = "Mô tả sản phẩm không được để trống") 
    @Size(min = 15, message = "Mô tả sản phẩm phải có ít nhất 15 ký tự")
    @Column(name = "mota")
    private String description;
    
    @Column(name = "noidung")
    private String content;
    
    @NotNull(message = "Giá không được để trống")
    @DecimalMin(value = "0.01", inclusive = true, message = "Giá phải lớn hơn 0")
    @Column(name = "gia")
    private BigDecimal price;
    
    @Column(name = "duong_dan_anh")
    private String imagePath;
    
    // Default constructor
    public Product() {}
    
    // Constructor with fields
    public Product(int code, String name, String description, String content, BigDecimal price, String imagePath) {
        this.code = code;
        this.name = name;
        this.description = description;
        this.content = content;
        this.price = price;
        this.imagePath = imagePath;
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
    
    public String getImagePath() {
        return imagePath;
    }

    public void setImagePath(String imagePath) {
        this.imagePath = imagePath;
    }
    
    @Override
    public String toString() {
        return "Product [code=" + code + ", name=" + name + ", description=" + description + 
               ", content=" + content + ", price=" + price + ", imagePath=" + imagePath + "]";
    }
}
