
import java.sql.*;
import java.util.Scanner;

public class Main {

    static final String URL =
        "jdbc:mysql://localhost:3306/xyz_company";
    static final String USER = "root";
    static final String PASSWORD = "";

    public static void main(String[] args) {

        Scanner input = new Scanner(System.in);

        try {
            // Connect to database
            Connection con = DriverManager.getConnection(
                URL, USER, PASSWORD
            );

            System.out.println("Database Connected Successfully!");

            int choice;

            do {
                System.out.println("\n===== XYZ EMPLOYEE SYSTEM =====");
                System.out.println("1. Register Employee");
                System.out.println("2. Delete Employee");
                System.out.println("3. Update Employee");
                System.out.println("4. Display Employee");
                System.out.println("5. Exit");

                System.out.print("Enter choice: ");
                choice = Integer.parseInt(input.nextLine());

                switch (choice) {

                    // A. Register Employee
                    case 1:

                        System.out.print("Enter ID: ");
                        int id = Integer.parseInt(input.nextLine());

                        System.out.print("Enter Name: ");
                        String name = input.nextLine();

                        System.out.print("Enter Phone: ");
                        String phone = input.nextLine();

                        System.out.print("Enter Gender: ");
                        String gender = input.nextLine();

                        System.out.print("Enter Position: ");
                        String position = input.nextLine();

                        String insert = "INSERT INTO employee VALUES (?, ?, ?, ?, ?)";

                        PreparedStatement ps =
                            con.prepareStatement(insert);

                        ps.setInt(1, id);
                        ps.setString(2, name);
                        ps.setString(3, phone);
                        ps.setString(4, gender);
                        ps.setString(5, position);

                        ps.executeUpdate();

                        System.out.println("Employee Registered Successfully!");
                        ps.close();
                        break;

                    // B. Delete Employee using ID
                    case 2:

                        System.out.print("Enter Employee ID: ");
                        int deleteId = Integer.parseInt(input.nextLine());

                        String delete =
                            "DELETE FROM employee WHERE id = ?";

                        PreparedStatement ps2 =
                            con.prepareStatement(delete);

                        ps2.setInt(1, deleteId);

                        int deleted = ps2.executeUpdate();

                        if (deleted > 0) {
                            System.out.println("Employee Deleted Successfully!");
                        } else {
                            System.out.println("Employee Not Found!");
                        }

                        ps2.close();
                        break;

                    // C. Update Employee
                    case 3:

                        System.out.print("Enter Employee ID: ");
                        int updateId = Integer.parseInt(input.nextLine());

                        System.out.print("Enter New Name: ");
                        String newName = input.nextLine();

                        System.out.print("Enter New Phone: ");
                        String newPhone = input.nextLine();

                        System.out.print("Enter New Gender: ");
                        String newGender = input.nextLine();

                        System.out.print("Enter New Position: ");
                        String newPosition = input.nextLine();

                        String update =
                            "UPDATE employee SET name=?, phone=?, gender=?, position=? WHERE id=?";

                        PreparedStatement ps3 =
                            con.prepareStatement(update);

                        ps3.setString(1, newName);
                        ps3.setString(2, newPhone);
                        ps3.setString(3, newGender);
                        ps3.setString(4, newPosition);
                        ps3.setInt(5, updateId);

                        int updated = ps3.executeUpdate();

                        if (updated > 0) {
                            System.out.println("Employee Updated Successfully!");
                        } else {
                            System.out.println("Employee Not Found!");
                        }

                        ps3.close();
                        break;

                    // D. Display Employee
                    case 4:

                        System.out.println("1. Display Specific Employee");
                        System.out.println("2. Display All Employees");

                        System.out.print("Enter choice: ");
                        int displayChoice =
                            Integer.parseInt(input.nextLine());

                        if (displayChoice == 1) {

                            System.out.print("Enter Employee ID: ");
                            int searchId =
                                Integer.parseInt(input.nextLine());

                            String select =
                                "SELECT * FROM employee WHERE id = ?";

                            PreparedStatement ps4 =
                                con.prepareStatement(select);

                            ps4.setInt(1, searchId);

                            ResultSet rs = ps4.executeQuery();

                            if (rs.next()) {
                                System.out.println("ID: " + rs.getInt("id"));
                                System.out.println("Name: " + rs.getString("name"));
                                System.out.println("Phone: " + rs.getString("phone"));
                                System.out.println("Gender: " + rs.getString("gender"));
                                System.out.println("Position: " + rs.getString("position"));
                            } else {
                                System.out.println("Employee Not Found!");
                            }

                            rs.close();
                            ps4.close();

                        } else if (displayChoice == 2) {

                            String selectAll =
                                "SELECT * FROM employee";

                            Statement st = con.createStatement();

                            ResultSet rs = st.executeQuery(selectAll);

                            while (rs.next()) {
                                System.out.println("\nID: " + rs.getInt("id"));
                                System.out.println("Name: " + rs.getString("name"));
                                System.out.println("Phone: " + rs.getString("phone"));
                                System.out.println("Gender: " + rs.getString("gender"));
                                System.out.println("Position: " + rs.getString("position"));
                                System.out.println("--------------------------");
                            }

                            rs.close();
                            st.close();

                        } else {
                            System.out.println("Invalid Choice!");
                        }

                        break;

                    case 5:
                        System.out.println("Program Exited!");
                        break;

                    default:
                        System.out.println("Invalid Choice!");
                }

            } while (choice != 5);

            con.close();
            input.close();

        } catch (SQLException e) {
            System.out.println("Database Error: " + e.getMessage());
        }
    }
}
