package com.springboot.dev_spring_boot_demo.entiy;

import jakarta.persistence.*;


@Entity
@Table(name = "customers")
public class Customer {
    
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    @Column(name = "id")
    private int id;
    

    @Column(name = "company_name")
    private String companyName;

    @Column(name = "street_address")
    private String streetAddress;


    @Column(name = "city")
    private String city;
    

    @Column(name = "region")
    private String region;
    

    @Column(name = "postal_code")
    private String postalCode;
    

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