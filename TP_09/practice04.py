
# Class: Patient
class Patient:

    def __init__(self, patient_id, name):
        self.patient_id = patient_id
        self.name = name


# Class: Doctor
class Doctor:

    def __init__(self, doctor_id, specialization):
        self.doctor_id = doctor_id
        self.specialization = specialization


# Class: Appointment
class Appointment:

    def __init__(self, patient, doctor, date, time):
        self.patient = patient
        self.doctor = doctor
        self.date = date
        self.time = time

    def display_information(self):

        print("\n=== Appointment Information ===")

        print("Patient ID:", self.patient.patient_id)
        print("Patient Name:", self.patient.name)

        print("Doctor ID:", self.doctor.doctor_id)
        print("Specialization:", self.doctor.specialization)

        print("Date:", self.date)
        print("Time:", self.time)


# Class: Hospital
class Hospital:

    def __init__(self, name):
        self.name = name
        self.appointments = []

    # Book Appointment
    def book_appointment(self, patient, doctor, date, time):

        appointment = Appointment(
            patient, doctor, date, time
        )

        self.appointments.append(appointment)

        print("Appointment booked successfully!")

    # Cancel Appointment
    def cancel_appointment(self, appointment):

        if appointment in self.appointments:
            self.appointments.remove(appointment)
            print("Appointment cancelled successfully!")
        else:
            print("Appointment not found!")

    # Display All Appointments
    def display_appointments(self):

        print("\n=== Hospital Appointments ===")

        for appointment in self.appointments:
            appointment.display_information()


# Create Objects
hospital = Hospital("ITC Hospital")

patient1 = Patient("P001", "Menghean")
patient2 = Patient("P002", "John")

doctor1 = Doctor("D001", "Cardiology")
doctor2 = Doctor("D002", "Dermatology")

# Book Appointments
hospital.book_appointment(
    patient1, doctor1, "15/12/2026", "09:00 AM"
)

hospital.book_appointment(
    patient2, doctor2, "16/12/2026", "10:00 AM"
)

# Display Appointments
hospital.display_appointments()

# Cancel First Appointment
appointment_to_cancel = hospital.appointments[0]

hospital.cancel_appointment(appointment_to_cancel)

# Display Again
hospital.display_appointments()
