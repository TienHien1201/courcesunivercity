//package com.springboot.dev_spring_boot_demo.security;
//
//import org.springframework.context.annotation.Bean;
//import org.springframework.context.annotation.Configuration;
//import org.springframework.security.config.annotation.web.builders.HttpSecurity;
//import org.springframework.security.provisioning.JdbcUserDetailsManager;
//import org.springframework.security.provisioning.UserDetailsManager;
//import org.springframework.security.web.SecurityFilterChain;
//
//import javax.sql.DataSource;
//
//@Configuration
//public class SecurityConfig {
//
//    @Bean
//    public UserDetailsManager userDetailsManager(DataSource dataSource) {
//        return new JdbcUserDetailsManager(dataSource);
//    }
//
//    @Bean
//    public SecurityFilterChain securityFilterChain(HttpSecurity http) throws Exception {
//        http.authorizeHttpRequests(authorize -> authorize
//                        .requestMatchers("/css/**", "/js/**", "/images/**", "/default1/css/**","/error/**").permitAll()
//                        // Trang Home ("/") cho phép USER, ADMIN, MANAGER truy cập
//                        .requestMatchers("/home/","/about/","/contact/","/drinks","/products/**").hasAnyRole("USER")
//                        .requestMatchers("/admin/**").hasAnyRole( "ADMIN", "MANAGER")
//                        // Các trang trong /admin/** chỉ cho ADMIN và MANAGER truy cập
//                        .requestMatchers("/customers/**","/products/**").hasAnyRole("ADMIN", "MANAGER")
//                        // Các trang trong /system/** chỉ cho ADMIN truy cập
//                        .requestMatchers("/system/**"," /authorities/**","/users/**").hasRole("MANAGER")
//
//                        // Tất cả các yêu cầu khác cần được xác thực
//                        .anyRequest().authenticated()
//                )
//                .formLogin(form -> form
//                        .loginPage("/login")
//                        .loginProcessingUrl("/authenticateTheUser")
//                        .defaultSuccessUrl("/", true) // Chuyển về trang chủ sau khi login thành công
//                        .permitAll()
//                )
//
//                .logout(logout -> logout
//                        .logoutUrl("/logout")  // URL xử lý logout
//                        .logoutSuccessUrl("/login") // Chuyển hướng sau khi logout
//                        .invalidateHttpSession(true)  // Xóa session
//                        .deleteCookies("JSESSIONID") // Xóa cookie đăng nhập
//                        .permitAll()
//                )
//                .exceptionHandling(exception -> exception
//                        // Trang lỗi khi truy cập không được phép
//                        .accessDeniedPage("/error")
//                );
//
//        return http.build();
//    }
//}


package com.springboot.dev_spring_boot_demo.security;

import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.security.config.annotation.web.builders.HttpSecurity;
import org.springframework.security.provisioning.JdbcUserDetailsManager;
import org.springframework.security.provisioning.UserDetailsManager;
import org.springframework.security.web.SecurityFilterChain;

import javax.sql.DataSource;

@Configuration
public class SecurityConfig {

    @Bean
    public UserDetailsManager userDetailsManager(DataSource dataSource) {
        return new JdbcUserDetailsManager(dataSource);
    }

    @Bean
    public SecurityFilterChain securityFilterChain(HttpSecurity http) throws Exception {
        http.authorizeHttpRequests(authorize -> authorize
                        .requestMatchers("/css/**", "/js/**", "/images/**", "/default1/css/**","/error/**").permitAll()
                        // Trang Home ("/") cho phép USER, ADMIN, MANAGER truy cập
                        .requestMatchers("/","/admin/products/list-product").hasAnyRole("USER", "ADMIN", "MANAGER")
                        .requestMatchers("/products/**").hasAnyRole("USER", "ADMIN", "MANAGER")
                        .requestMatchers("/admin/**").hasAnyRole( "ADMIN", "MANAGER")
                        // Các trang trong /admin/** chỉ cho ADMIN và MANAGER truy cập
                        // Các trang trong /system/** chỉ cho ADMIN truy cập
                        .requestMatchers("/system/**").hasRole("MANAGER")

                        // Tất cả các yêu cầu khác cần được xác thực
                        .anyRequest().authenticated()
                )
                .formLogin(form -> form
                        .loginPage("/login")
                        .loginProcessingUrl("/authenticateTheUser")
                        .defaultSuccessUrl("/", true) // Chuyển về trang chủ sau khi login thành công
                        .permitAll()
                )

                .logout(logout -> logout
                        .logoutUrl("/logout")  // URL xử lý logout
                        // .logoutSuccessUrl("/login") // Chuyển hướng sau khi logout
                        .invalidateHttpSession(true)  // Xóa session
                        .deleteCookies("JSESSIONID") // Xóa cookie đăng nhập
                        .permitAll()
                )
                .exceptionHandling(exception -> exception
                        // Trang lỗi khi truy cập không được phép
                        .accessDeniedPage("/error")
                );

        return http.build();
    }
}