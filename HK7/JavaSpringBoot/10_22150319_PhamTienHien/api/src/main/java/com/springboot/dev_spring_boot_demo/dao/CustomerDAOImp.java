package com.springboot.dev_spring_boot_demo.dao;


import com.springboot.dev_spring_boot_demo.entiy.Customer;
import jakarta.persistence.EntityManager;
import jakarta.persistence.TypedQuery;
import jakarta.transaction.Transactional;
import org.springframework.stereotype.Repository;

import java.util.List;

@Repository
public class CustomerDAOImp implements CustomerDAO {

    private EntityManager em;
    
    public CustomerDAOImp(EntityManager em) {
        this.em = em;
    }

    @Override
    public Customer getCustomerById(int id) {
        return em.find(Customer.class, id);
    }

    @Override
    public List<Customer> getAllCustomers() {
        TypedQuery<Customer> query = em.createQuery("from Customer", Customer.class);
        return query.getResultList();
    }

    @Override
    @Transactional
    public Customer save(Customer customer) {
        return em.merge(customer);
    }

    @Override
    @Transactional
    public void delete(int id) {
        em.remove(em.find(Customer.class, id));
    }

    @Override
    @Transactional
    public Customer updateCustomer(Customer customer) {
        // First check if the customer exists
        Customer existingCustomer = em.find(Customer.class, customer.getId());
        if (existingCustomer == null) {
            throw new RuntimeException("Customer with ID " + customer.getId() + " not found");
        }
        return em.merge(customer);
    }
}
