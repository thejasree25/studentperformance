// ================= SECTION SWITCH =================
function show(id){
    document.querySelectorAll(".section").forEach(sec=>{
        sec.style.display = "none";
    });
    document.getElementById(id).style.display = "block";
}

// ================= DARK MODE =================
function toggle(){
    document.body.classList.toggle("dark");
}

// ================= CHATBOT =================
function chatbot(){

    let study = document.querySelector("input[name='study_hours']")?.value;
    let attendance = document.querySelector("input[name='attendance']")?.value;
    let sleep = document.querySelector("input[name='sleep_hours']")?.value;

    let output = document.getElementById("chatOutput");

    // ✅ FULL VALIDATION
    if(!study || !attendance || !sleep){
        output.innerHTML = "<p style='color:red;'>⚠️ Please fill all required fields first!</p>";
        return;
    }

    // ✅ CONVERT TO NUMBERS
    study = parseFloat(study);
    attendance = parseFloat(attendance);
    sleep = parseFloat(sleep);

    let tips = [];

    // ================= RULE ENGINE =================

    // Study
    if(study < 2){
        tips.push("📉 Very low study hours → increase to 4-6 hrs/day");
    } else if(study < 4){
        tips.push("📘 Try to study more consistently");
    } else {
        tips.push("✅ Good study routine");
    }

    // Attendance
    if(attendance < 60){
        tips.push("🚨 Critical attendance → risk of failure");
    } else if(attendance < 75){
        tips.push("📊 Improve attendance above 75%");
    } else {
        tips.push("✅ Attendance is good");
    }

    // Sleep
    if(sleep < 5){
        tips.push("😴 Very low sleep → affects memory & focus");
    } else if(sleep < 6){
        tips.push("⚠️ Try to sleep at least 6-8 hours");
    } else {
        tips.push("✅ Healthy sleep pattern");
    }

    // Final summary
    if(tips.length === 0){
        tips.push("🔥 Excellent performance!");
    }

    // ================= OUTPUT UI =================
    output.innerHTML = `
        <h3>📊 Personalized Suggestions</h3>
        <ul>
            ${tips.map(t => `<li>${t}</li>`).join("")}
        </ul>
    `;
}