
let students = JSON.parse(
    localStorage.getItem("students")
) || [];

const studentForm = document.getElementById("studentForm");
const studentTable = document.getElementById("studentTable");
const totalStudents = document.getElementById("totalStudents");
const searchInput = document.getElementById("searchInput");
const emptyMessage = document.getElementById("emptyMessage");

function saveStudents() {
    localStorage.setItem("students", JSON.stringify(students));
}

function displayStudents(list = students) {

    studentTable.innerHTML = "";

    totalStudents.textContent = students.length;

    emptyMessage.style.display =
        list.length === 0 ? "block" : "none";

    list.forEach((student, index) => {

        const row = document.createElement("tr");

        const values = [
            index + 1,
            student.name,
            student.roll,
            student.department,
            student.year,
            student.email,
            student.phone
        ];

        values.forEach(value => {
            const cell = document.createElement("td");
            cell.textContent = value;
            row.appendChild(cell);
        });

        const actionCell = document.createElement("td");

        const editButton = document.createElement("button");
        editButton.textContent = "Edit";
        editButton.className = "edit-btn";
        editButton.addEventListener("click", () => {
            editStudent(students.indexOf(student));
        });

        const deleteButton = document.createElement("button");
        deleteButton.textContent = "Delete";
        deleteButton.className = "delete-btn";
        deleteButton.addEventListener("click", () => {
            deleteStudent(students.indexOf(student));
        });

        actionCell.appendChild(editButton);
        actionCell.appendChild(deleteButton);

        row.appendChild(actionCell);
        studentTable.appendChild(row);
    });
}

studentForm.addEventListener("submit", function(event) {

    event.preventDefault();

    const student = {
        name: document.getElementById("name").value.trim(),
        roll: document.getElementById("roll").value.trim(),
        department: document.getElementById("department").value,
        year: document.getElementById("year").value,
        email: document.getElementById("email").value.trim(),
        phone: document.getElementById("phone").value.trim()
    };

    const editIndex = document.getElementById("editIndex").value;

    const duplicateRoll = students.some((item, index) =>
        item.roll.toLowerCase() === student.roll.toLowerCase()
        && index !== Number(editIndex)
    );

    if (duplicateRoll) {
        alert("This roll number already exists!");
        return;
    }

    if (editIndex === "") {
        students.push(student);
        alert("Student added successfully!");
    } else {
        students[Number(editIndex)] = student;
        alert("Student updated successfully!");
    }

    saveStudents();
    displayStudents();
    resetForm();
});

function editStudent(index) {

    const student = students[index];

    document.getElementById("name").value = student.name;
    document.getElementById("roll").value = student.roll;
    document.getElementById("department").value = student.department;
    document.getElementById("year").value = student.year;
    document.getElementById("email").value = student.email;
    document.getElementById("phone").value = student.phone;

    document.getElementById("editIndex").value = index;

    document.getElementById("formTitle").textContent = "Edit Student";
    document.getElementById("submitBtn").textContent = "Update Student";

    document.querySelector(".form-section").scrollIntoView({
        behavior: "smooth"
    });
}

function deleteStudent(index) {

    const confirmDelete = confirm(
        "Are you sure you want to delete this student?"
    );

    if (confirmDelete) {
        students.splice(index, 1);
        saveStudents();
        displayStudents();
        resetForm();
    }
}

function resetForm() {

    studentForm.reset();

    document.getElementById("editIndex").value = "";

    document.getElementById("formTitle").textContent =
        "Add New Student";

    document.getElementById("submitBtn").textContent =
        "Add Student";
}

document.getElementById("resetBtn").addEventListener(
    "click", resetForm
);

searchInput.addEventListener("input", function() {

    const searchValue = this.value.toLowerCase();

    const filteredStudents = students.filter(student =>
        student.name.toLowerCase().includes(searchValue) ||
        student.roll.toLowerCase().includes(searchValue)
    );

    displayStudents(filteredStudents);
});

// Display saved records when the website opens
displayStudents();
                 
