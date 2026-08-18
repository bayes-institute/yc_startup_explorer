# Claim Health | About Us

**URL:** https://www.claimhealth.com/about-us
**Description:** Why Claim Health exists—and the team building modern revenue infrastructure for post-acute care providers.

---

### Better Care Starts with Better Systems.

Building the infrastructure home-based care deserves.

#### Meet the Founders

HOVER FOR FOUNDER BIO

Kevin Calcado
Go-to-market leader across multiple venture-backed healthtech companies. Believes the best software gets built next to the people using it. Co-founded Claim Health to give the industry the infrastructure it's always deserved.
JJ Ram
Engineering leader who's built and scaled healthcare platforms serving thousands of providers. Believes technology should remove burden, not create it. Co-founded Claim Health so the teams doing the hardest work have systems that work as hard as they do.

.founder-bio {
  opacity: 0;
  transition: opacity 0.4s cubic-bezier(0.6, 0.6, 0, 1);
}
.body-medium.is-bio,
.label-large.is-bio {
  opacity: 0;
  transform: translateY(6px);
  transition: opacity 0.4s cubic-bezier(0.6, 0.6, 0, 1), 
              transform 0.4s cubic-bezier(0.6, 0.6, 0, 1);
}
.founder-link-flex {
  opacity: 0;
  transition: opacity 0.4s cubic-bezier(0.6, 0.6, 0, 1);
}

/* Hover states - only on devices that support hover */
@media (hover: hover) and (pointer: fine) {
  .founder-link:hover .founder-bio {
    opacity: 1;
    transition: opacity 0.6s cubic-bezier(0.6, 0.6, 0, 1);
  }
  .founder-link:hover .body-medium.is-bio,
  .founder-link:hover .label-large.is-bio {
    opacity: 1;
    transform: translateY(0);
    transition: opacity 0.6s cubic-bezier(0.6, 0.6, 0, 1) 0.3s,
                transform 0.6s cubic-bezier(0.6, 0.6, 0, 1) 0.3s;
  }
  .founder-link:hover .founder-link-flex {
    opacity: 1;
    transition: opacity 0.6s cubic-bezier(0.6, 0.6, 0, 1) 0.6s;
  }
}

/* Active state for mobile/tablet tap */
.founder-link.active .founder-bio {
  opacity: 1;
  transition: opacity 0.6s cubic-bezier(0.6, 0.6, 0, 1);
}
.founder-link.active .body-medium.is-bio,
.founder-link.active .label-large.is-bio {
  opacity: 1;
  transform: translateY(0);
  transition: opacity 0.6s cubic-bezier(0.6, 0.6, 0, 1) 0.3s,
              transform 0.6s cubic-bezier(0.6, 0.6, 0, 1) 0.3s;
}
.founder-link.active .founder-link-flex {
  opacity: 1;
  transition: opacity 0.6s cubic-bezier(0.6, 0.6, 0, 1) 0.6s;
}



// Only run on tablets and below (991px is Webflow tablet breakpoint)
if (window.innerWidth <= 991) {
  document.querySelectorAll('.founder-link').forEach(link => {
    link.addEventListener('click', (e) => {
      e.preventDefault();
      
      // Close all other founder links
      document.querySelectorAll('.founder-link').forEach(other => {
        if (other !== link) {
          other.classList.remove('active');
        }
      });
      
      // Toggle this one
      link.classList.toggle('active');
    });
  });
  
  // Close when clicking outside
  document.addEventListener('click', (e) => {
    if (!e.target.closest('.founder-link')) {
      document.querySelectorAll('.founder-link').forEach(link => {
        link.classList.remove('active');
      });
    }
  });
}

Build What Matters
Join us in fixing the systems behind care, and help give healthcare teams tools they can finally rely on.
View Open Roles

##### Build What Matters

Join us in fixing the systems behind care, and help give healthcare teams tools they can finally rely on.
