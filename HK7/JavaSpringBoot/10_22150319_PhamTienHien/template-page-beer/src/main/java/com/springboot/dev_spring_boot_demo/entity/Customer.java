package com.springboot.dev_spring_boot_demo.entity;

import jakarta.persistence.*;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.Pattern;
import jakarta.validation.constraints.Size;

@Entity
@Table(name = "customers")
public class Customer {
    
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    @Column(name = "id")
    private int id;
    
    @NotBlank(message = "Tên công ty không được để trống")
    @Size(min = 10, max = 15, message = "Tên công ty phải từ 10 đến 15 ký tự")
    @Pattern(regexp = ".*[a-zA-Z].*[0-9].*|.*[0-9].*[a-zA-Z].*", message = "Tên công ty phải chứa cả chữ và số")
    @Column(name = "company_name")
    private String companyName;
    
    @NotBlank(message = "Địa chỉ không được để trống")
    @Size(min = 15, message = "Địa chỉ phải có ít nhất 15 ký tự")
    @Pattern(regexp = ".*[a-zA-Z].*[0-9].*|.*[0-9].*[a-zA-Z].*", message = "Địa chỉ phải chứa cả chữ và số")
    @Column(name = "street_address")
    private String streetAddress;
    
    @NotBlank(message = "Thành phố không được để trống")
    @Pattern(regexp = "^[a-zA-Z\\sÀÁÂÃÈÉÊÌÍÒÓÔÕÙÚĂĐĨŨƠàáâãèéêìíòóôõùúăđĩũơƯĂẠẢẤẦẨẪẬẮẰẲẴẶẸẺẼỀỀỂưăạảấầẩẫậắằẳẵặẹẻẽềềểỄỆỈỊỌỎỐỒỔỖỘỚỜỞỠỢỤỦỨỪễếệỉịọỏốồổỗộớờởỡợụủứừỬỮỰỲỴÝỶỸửữựỳỵỷỹ]+$", message = "Thành phố chỉ được chứa chữ cái")
    @Column(name = "city")
    private String city;
    
    @NotBlank(message = "Vùng không được để trống")
    @Column(name = "region")
    private String region;
    
    @NotBlank(message = "Mã bưu điện không được để trống")
    @Pattern(regexp = "^[0-9]{6}$", message = "Mã bưu điện phải có đúng 6 chữ số")
    @Column(name = "postal_code")
    private String postalCode;
    
    @NotBlank(message = "Quốc gia không được để trống")
    @Pattern(regexp = "^[a-zA-Z\\sÀÁÂÃÈÉÊÌÍÒÓÔÕÙÚĂĐĨŨƠàáâãèéêìíòóôõùúăđĩũơƯĂẠẢẤẦẨẪẬẮẰẲẴẶẸẺẼỀỀỂưăạảấầẩẫậắằẳẵặẹẻẽềềểỄỆỈỊỌỎỐỒỔỖỘỚỜỞỠỢỤỦỨỪễếệỉịọỏốồổỗộớờởỡợụủứừỬỮỰỲỴÝỶỸửữựỳỵỷỹ]+$", message = "Quốc gia chỉ được chứa chữ cái")
    @Column(name = "country")
    private String country;
    
    // Default constructor
    public Customer() {}
    
    // Constructor with fields
    public Customer(String companyName, String streetAddress, String city, 
                   String region, String postalCode, String country) {
        this.companyName = companyName;
        this.streetAddress = streetAddress;
        this.city = city;
        this.region = region;
        this.postalCode = postalCode;
        this.country = country;
    }
    
    // Getters and Setters
    public int getId() {
        return id;
    }

    public void setId(int id) {
        this.id = id;
    }

    public String getCompanyName() {
        return companyName;
    }

    public void setCompanyName(String companyName) {
        this.companyName = companyName;
    }

    public String getStreetAddress() {
        return streetAddress;
    }

    public void setStreetAddress(String streetAddress) {
        this.streetAddress = streetAddress;
    }

    public String getCity() {
        return city;
    }

    public void setCity(String city) {
        this.city = city;
    }

    public String getRegion() {
        return region;
    }

    public void setRegion(String region) {
        this.region = region;
    }

    public String getPostalCode() {
        return postalCode;
    }

    public void setPostalCode(String postalCode) {
        this.postalCode = postalCode;
    }

    public String getCountry() {
        return country;
    }

    public void setCountry(String country) {
        this.country = country;
    }
    
    @Override
    public String toString() {
        return "Customer [id=" + id + ", companyName=" + companyName + 
               ", streetAddress=" + streetAddress + ", city=" + city + 
               ", region=" + region + ", postalCode=" + postalCode + 
               ", country=" + country + "]";
    }
}