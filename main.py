"""
Checkout System Simulation - SOFE 4820U Assignment 1
Discrete-event simulation of a single cashier checkout system
"""

import random
from Customer import Customer
from Cashier import Cashier

# Set random seed for reproducibility
random.seed(42)

def run_simulation(target_customer_count):
    """
    Run discrete-event simulation for checkout system
    
    Args:
        target_customer_count: Target number of customers to simulate
        
    Returns:
        customers: List of Customer objects
        cashier: Cashier object
    """
    cashier = Cashier()
    customers = []
    current_time = 0  # Minutes since 8:00 AM
    closing_time = 540  # 5:00 PM = 9 hours * 60 minutes
    
    customer_count = 0
    
    # Generate customers until we reach target or closing time
    while customer_count < target_customer_count:
        interarrival = random.uniform(1, 10)  
        
        potential_arrival_time = current_time + interarrival
        
        # Stop if next customer would arrive after closing
        if potential_arrival_time > closing_time:
            break
        
        current_time = potential_arrival_time
        customer_count += 1
        
        service_time = random.choices([2, 3, 4, 5], weights=[0.1, 0.3, 0.4, 0.2])[0]
        
        cust = Customer(customer_count, interarrival, current_time, service_time)
        
        cust.service_start = max(cust.arrival_time, cashier.next_available_time)
        cust.waiting_time = cust.service_start - cust.arrival_time
        cust.service_end = cust.service_start + cust.service_time
        cust.time_in_system = cust.service_end - cust.arrival_time
        
        cashier.serve_customer(cust)
        customers.append(cust)
    
    return customers, cashier


def calculate_metrics(customers, cashier):
    """Calculate performance metrics"""
    n = len(customers)
    
    if n == 0:
        return None
    
    # Calculate metrics
    total_waiting = sum(c.waiting_time for c in customers)
    total_in_system = sum(c.time_in_system for c in customers)
    num_waited = sum(1 for c in customers if c.waiting_time > 0)
    
    total_simulation_time = customers[-1].service_end
    
    metrics = {
        'num_customers': n,
        'avg_waiting_time': total_waiting / n,
        'avg_time_in_system': total_in_system / n,
        'prob_wait': num_waited / n,
        'cashier_utilization': (cashier.total_service_time / total_simulation_time) * 100,
        'idle_time_percentage': (cashier.total_idle_time / total_simulation_time) * 100,
        'total_simulation_time': total_simulation_time
    }
    
    return metrics


def print_simulation_table(customers, case_name):
    """Print detailed simulation table"""
    print(f"\n{'='*100}")
    print(f"SIMULATION TABLE - {case_name}")
    print(f"{'='*100}")
    print(f"{'ID':<5} {'Inter-Arr':<12} {'Arrival':<10} {'Srv Start':<12} {'Service':<10} "
          f"{'Srv End':<10} {'Wait':<10} {'In System':<12}")
    print('-'*100)
    
    for c in customers:
        print(f"{c.id:<5} {c.interarrival_time:<12.2f} {c.arrival_time:<10.2f} "
              f"{c.service_start:<12.2f} {c.service_time:<10} "
              f"{c.service_end:<10.2f} {c.waiting_time:<10.2f} {c.time_in_system:<12.2f}")
    
    print('='*100)


def print_metrics(metrics, case_name):
    """Print performance metrics"""
    print(f"\n{'='*60}")
    print(f"PERFORMANCE METRICS - {case_name}")
    print(f"{'='*60}")
    print(f"Customers served:              {metrics['num_customers']}")
    print(f"Avg waiting time:              {metrics['avg_waiting_time']:.2f} minutes")
    print(f"Avg time in system:            {metrics['avg_time_in_system']:.2f} minutes")
    print(f"Probability of waiting:        {metrics['prob_wait']:.2%}")
    print(f"Cashier utilization:           {metrics['cashier_utilization']:.2f}%")
    print(f"Idle time percentage:          {metrics['idle_time_percentage']:.2f}%")
    print(f"Total simulation time:         {metrics['total_simulation_time']:.2f} minutes")
    print('='*60)


def print_comparison(all_metrics):
    """Print comparison table"""
    print(f"\n{'='*80}")
    print("COMPARATIVE SUMMARY")
    print(f"{'='*80}")
    print(f"{'Metric':<30} {'20 Customers':<15} {'40 Customers':<15} {'60 Customers':<15}")
    print('-'*80)
    
    metrics_to_compare = [
        ('Customers Served', 'num_customers', ''),
        ('Avg Waiting Time (min)', 'avg_waiting_time', '.2f'),
        ('Avg Time in System (min)', 'avg_time_in_system', '.2f'),
        ('Probability of Waiting', 'prob_wait', '.2%'),
        ('Cashier Utilization (%)', 'cashier_utilization', '.2f'),
        ('Idle Time (%)', 'idle_time_percentage', '.2f')
    ]
    
    for label, key, fmt in metrics_to_compare:
        if fmt == '.2f':
            row = f"{label:<30} {all_metrics[0][key]:<15.2f} {all_metrics[1][key]:<15.2f} {all_metrics[2][key]:<15.2f}"
        elif fmt == '.2%':
            row = f"{label:<30} {all_metrics[0][key]:<15.2%} {all_metrics[1][key]:<15.2%} {all_metrics[2][key]:<15.2%}"
        else:
            row = f"{label:<30} {all_metrics[0][key]:<15} {all_metrics[1][key]:<15} {all_metrics[2][key]:<15}"
        print(row)
    
    print('='*80)


def print_analysis(all_metrics):
    """Print analysis and recommendation"""
    print(f"\n{'='*80}")
    print("ANALYSIS AND RECOMMENDATION")
    print(f"{'='*80}")
    
    print("\n1. WAITING TIME TRENDS:")
    for i, target in enumerate([20, 40, 60]):
        print(f"   {target} customers: {all_metrics[i]['avg_waiting_time']:.2f} min average wait, "
              f"{all_metrics[i]['prob_wait']:.1%} had to wait")
    
    print("\n2. CASHIER UTILIZATION:")
    for i, target in enumerate([20, 40, 60]):
        util = all_metrics[i]['cashier_utilization']
        status = "✓ Good" if util < 85 else "⚠ High"
        print(f"   {target} customers: {util:.1f}% [{status}]")
    
    print("\n3. RECOMMENDATION:")
    max_util = max(m['cashier_utilization'] for m in all_metrics)
    
    if max_util < 85:
        print("   ✓ ONE CASHIER IS SUFFICIENT")
        print("   Utilization stays below 85% threshold in all scenarios.")
    else:
        print("   ⚠ ONE CASHIER IS MARGINALLY ADEQUATE")
        print("   Utilization reaches 85% in some scenarios.")
        print("   Consider a second cashier during peak periods.")
    
    print('='*80)


def main():
    """Main function"""
    print("="*80)
    print("CHECKOUT SYSTEM SIMULATION - SOFE 4820U Assignment 1")
    print("="*80)
    
    print("\nASSUMPTIONS:")
    print("• Store hours: 8:00 AM to 5:00 PM (540 minutes)")
    print("• Interarrival times: Uniform(1, 10) minutes")
    print("• Service times: P(2)=0.1, P(3)=0.3, P(4)=0.4, P(5)=0.2")
    print("• Single cashier, FCFS queue, no balking/reneging")
    
    # Run three cases
    cases = [20, 40, 60]
    all_metrics = []
    
    for target in cases:
        print(f"\n{'='*80}")
        print(f"CASE: {target} CUSTOMERS")
        print(f"{'='*80}")
        
        # Run simulation
        customers, cashier = run_simulation(target)
        
        # Print results
        print_simulation_table(customers, f"{target} Customers")
        
        # Calculate and print metrics
        metrics = calculate_metrics(customers, cashier)
        print_metrics(metrics, f"{target} Customers")
        
        all_metrics.append(metrics)
    
    # Print comparison and analysis
    print_comparison(all_metrics)
    print_analysis(all_metrics)
    


if __name__ == "__main__":
    main()