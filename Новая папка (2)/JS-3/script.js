const company = {
  name: "TechSoft",
  founded: 2015,
  address: {
    country: "Kyrgyzstan",
    city: "Bishkek",
    office: {
      floor: 5,
      room: 501
    }
  },
  employees: [
    {
      id: 1,
      name: "Аскар",
      position: "Frontend Developer",
      skills: ["HTML", "CSS", "JavaScript", "React"],
      salary: 2000,
      contacts: {
        email: "askar@mail.com",
        phone: "+996700111111"
      }
    },
    {
      id: 2,
      name: "Айжан",
      position: "Backend Developer",
      skills: ["Node.js", "Express", "MongoDB"],
      salary: 2200,
      contacts: {
        email: "aijan@mail.com",
        phone: "+996700222222"
      }
    }
  ],
  projects: [
    {
      name: "AirTicket",
      status: "active",
      team: ["Аскар", "Айжан"]
    },
    {
      name: "FoodDelivery",
      status: "planning",
      team: ["Айжан"]
    }
  ]
};






//  1. Биринчи кызматкердин аты

// console.log(company.employees[0].name);


// 2. Айжандын email


// 3. Биринчи кызматкердин биринчи skill
// 4. Офистин этажы
// 5. Биринчи проекттин аты
// 6. Бардык кызматкерлердин аттарын чыгарыңыз
// 7.Айлыгы 2100дөн көп болгон кызматкерлерди табыңыз
// 8. “Backend Developer” болгон кызматкерди табыңыз
// 9. Бардык кызматкерлердин айлыктарынын суммасын табыңыз
// 10. Бардык кызматкерлердин бардык skills массивин бир массивге бириктириңиз
// 11. “AirTicket” проектинде иштеген адамдарды чыгарыңыз
// 12. “React” билген кызматкерлерди табыңыз
// 13. Бардык кызматкерлердин email даректерин чыгарыңыз
// 14. Эң көп skill билген кызматкер табыңыз
// 15. “planning” статусу бар проекттерди табыңыз





