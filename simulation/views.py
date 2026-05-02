from rest_framework import viewsets
from rest_framework.decorators import action, api_view
from rest_framework.response import Response
from .models import Simulation
from .serializers import SimulationSerializer
from .engine import crear_cuadricula, avanzar_simulacion
from .weather import obtener_clima

class SimulationViewSet(viewsets.ModelViewSet):
    queryset = Simulation.objects.all()
    serializer_class = SimulationSerializer

    def create(self, request, *args, **kwargs):
        size = int(request.data.get('size', 50))
        p = float(request.data.get('p', 0.05))
        f = float(request.data.get('f', 0.001))
        
        grid = crear_cuadricula(size)
        
        sim = Simulation.objects.create(
            size=size,
            p=p,
            f=f,
            grid=grid,
            fire_history={"incendios": []}
        )
        serializer = self.get_serializer(sim)
        return Response(serializer.data)

    @action(detail=True, methods=['post'])
    def step(self, request, pk=None):
        sim = self.get_object()
        pasos = int(request.data.get('steps', 1))
        
        if 'p' in request.data:
            sim.p = float(request.data['p'])
        if 'f' in request.data:
            sim.f = float(request.data['f'])

        for _ in range(pasos):
            nuevo_grid, densidad, tamano_incendio = avanzar_simulacion(sim.grid, sim.p, sim.f)
            sim.grid = nuevo_grid
            sim.steps_count += 1
            sim.tree_density = densidad
            if tamano_incendio > 0:
                sim.fire_history["incendios"].append(tamano_incendio)

        sim.save()
        serializer = self.get_serializer(sim)
        return Response(serializer.data)

@api_view(['GET'])
def vista_clima(request):
    ciudad = request.GET.get('city', 'Madrid')
    p, f = obtener_clima(ciudad)
    return Response({"p": p, "f": f})
    
    